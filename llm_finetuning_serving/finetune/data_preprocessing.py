"""Loss-preserving chat preprocessing. No truncation or dataset mutation."""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass


@dataclass
class Sample:
    split: str
    line: int
    schema: str
    messages: list[dict]
    metadata: dict
    warnings: list[str]
    question_text: str | None = None

    @property
    def question(self):
        # Only instruction, without reference document, for leakage comparison.
        return self.question_text if self.question_text is not None else self.messages[-2]["content"]

    @property
    def answer(self):
        return self.messages[-1]["content"]


def walk_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield str(k)
            yield from walk_strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from walk_strings(v)


def parse_sample(row, split="train", line=1):
    if not isinstance(row, dict):
        raise ValueError("not_object")
    families = [bool(set(row) & set(keys)) for keys in
                [("instruction", "input", "output"), ("messages",), ("prompt", "completion")]]
    if sum(families) != 1:
        raise ValueError("ambiguous_or_unknown_schema")
    warnings = []
    metadata = row.get("metadata", {})
    if not isinstance(metadata, dict):
        raise ValueError("metadata_not_object")
    metadata = dict(metadata)
    for key in ("sample_id", "source_record_id", "law_id", "law_name", "domain", "supporting_quote"):
        if key in metadata and not isinstance(metadata[key], str):
            raise ValueError("invalid_metadata_type:" + key)
    for key in ("source_hash", "source_file"):
        if metadata.get(key) is not None and not isinstance(metadata[key], str):
            raise ValueError("invalid_metadata_type:" + key)
    question_text = None

    def string(field, allow_empty=False):
        v = row.get(field)
        if not isinstance(v, str) or (not allow_empty and not v.strip()):
            raise ValueError("invalid_or_missing:" + field)
        return v

    if families[0]:
        schema = "instruction_input_output"
        instruction, context, answer = string("instruction"), string("input", True), string("output")
        messages = [{"role": "user", "content": instruction + ("\n\n" + context if context else "")},
                    {"role": "assistant", "content": answer}]
        question_text = instruction
        supported = {"instruction", "input", "output", "metadata"}
    elif families[1]:
        schema, messages = "messages", row["messages"]
        supported = {"messages", "metadata"}
        if not isinstance(messages, list) or len(messages) < 2:
            raise ValueError("invalid_messages")
        expected = "user"
        for i, m in enumerate(messages):
            if (not isinstance(m, dict) or set(m) != {"role", "content"}
                    or not isinstance(m["content"], str) or not m["content"].strip()):
                raise ValueError("invalid_message_content_or_fields")
            if i == 0 and m["role"] == "system":
                continue
            if m["role"] != expected:
                raise ValueError("invalid_role_or_order")
            expected = "assistant" if expected == "user" else "user"
        if messages[-1]["role"] != "assistant":
            raise ValueError("missing_assistant_answer")
    else:
        schema = "prompt_completion"
        messages = [{"role": "user", "content": string("prompt")},
                    {"role": "assistant", "content": string("completion")}]
        supported = {"prompt", "completion", "metadata"}
    if set(row) - supported:
        raise ValueError("unsupported_fields:" + ",".join(sorted(set(row) - supported)))
    for text in walk_strings(row):
        if any(unicodedata.category(c) in {"Cc", "Cf"} and c not in "\n\t\r" for c in text):
            raise ValueError("control_character")
        if any(0xD800 <= ord(c) <= 0xDFFF for c in text) or "\ufffd" in text or "\ufeff" in text:
            raise ValueError("invalid_unicode_or_bom")
        if unicodedata.normalize("NFC", text) != text:
            warnings.append("non_NFC_unicode")
        if len(text) > 100_000:
            warnings.append("very_long_text")
    if not any(ord(c) > 127 for m in messages for c in m["content"]):
        warnings.append("no_non_ASCII_text_check_language_manually")
    return Sample(split, line, schema, messages, metadata, sorted(set(warnings)), question_text)


def encode_sample(sample, tokenizer, max_length=2048):
    """Prove token-prefix boundaries with the actual template, fail if unsupported.

    Includes each assistant EOS; excludes role headers and template trailing newline.
    Prefix stability is tested, never assumed from a special-token string heuristic.
    """
    if not tokenizer.chat_template or tokenizer.eos_token_id is None or tokenizer.pad_token_id is None:
        raise ValueError("missing_template_eos_or_pad")
    for m in sample.messages:
        if any(s and s in m["content"] for s in tokenizer.all_special_tokens):
            raise ValueError("embedded_special_token_needs_review")
    ids = tokenizer.apply_chat_template(sample.messages, tokenize=True, add_generation_prompt=False)
    labels = [-100] * len(ids)
    spans = []
    for i, m in enumerate(sample.messages):
        if m["role"] != "assistant":
            continue
        start_ids = tokenizer.apply_chat_template(sample.messages[:i], tokenize=True, add_generation_prompt=True)
        end_ids = tokenizer.apply_chat_template(sample.messages[:i+1], tokenize=True, add_generation_prompt=False)
        start, end = len(start_ids), len(end_ids)
        if ids[:start] != start_ids or ids[:end] != end_ids:
            raise ValueError("template_token_prefix_not_stable")
        eos_positions = [k for k in range(start, end) if ids[k] == tokenizer.eos_token_id]
        if len(eos_positions) != 1:
            raise ValueError("assistant_EOS_not_unique")
        stop = eos_positions[0] + 1
        if stop <= start + 1:
            raise ValueError("assistant_has_no_content_tokens")
        decoded = tokenizer.decode(ids[start:stop-1], skip_special_tokens=False)
        if decoded != m["content"]:
            raise ValueError("assistant_content_roundtrip_mismatch")
        labels[start:stop] = ids[start:stop]
        spans.append([start, stop])
    if not spans or all(x == -100 for x in labels):
        raise ValueError("all_labels_masked")
    return {"input_ids": ids, "attention_mask": [1] * len(ids), "labels": labels,
            "audit": {"length": len(ids), "overlength": len(ids) > max_length,
                      "assistant_spans": spans, "supervised_tokens": sum(v != -100 for v in labels),
                      "answer_lost_if_right_truncated": any(end > max_length for _, end in spans)}}


class AssistantCollator:
    """Dynamic right-padding; never recompute labels (pad may equal EOS)."""
    def __init__(self, pad_token_id):
        self.pad_token_id = pad_token_id

    def lists(self, features):
        length = max(len(f["input_ids"]) for f in features)
        return {key: [list(f[key]) + [pad] * (length - len(f[key])) for f in features]
                for key, pad in [("input_ids", self.pad_token_id), ("attention_mask", 0), ("labels", -100)]}

    def __call__(self, features):
        import torch
        return {k: torch.tensor(v, dtype=torch.long) for k, v in self.lists(features).items()}
