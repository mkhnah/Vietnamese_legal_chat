"""
Unit tests for Legal Benchmark Schema (Draft 2020-12) and Benchmark Dataset integrity.
Covers Task 5.1 requirements:
- Schema Draft 2020-12 validity
- Strict single question_type enum ('direct', 'scenario', 'negative')
- Domain prefix consistency (LD -> lao_dong, GD -> giao_duc, TT -> thue_tro)
- relevant_chunk_ids uniqueness and corpus existence
- evaluation_metadata structure
- Negative/unanswerable question semantics
"""

import copy
import json
import sys
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.benchmark_schema_validator import (
    load_schema,
    load_known_chunk_ids,
    validate_single_question,
    validate_benchmark_dataset,
    DEFAULT_SCHEMA_PATH,
    DEFAULT_BENCHMARK_PATH,
    DEFAULT_CHUNKS_PATH,
)


@pytest.fixture(scope="module")
def schema_and_validator():
    return load_schema(DEFAULT_SCHEMA_PATH)


@pytest.fixture(scope="module")
def known_chunks():
    return load_known_chunk_ids(DEFAULT_CHUNKS_PATH)


@pytest.fixture
def valid_question_template():
    return {
        "id": "LD_001",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Sinh viên làm thêm part-time có bắt buộc phải ký hợp đồng lao động bằng văn bản không?",
        "ground_truth_answer": "Theo quy định tại Điều 14 Bộ luật Lao động 2019...",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 14,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng lao động phải được giao kết bằng văn bản...",
            }
        ],
        "keywords": ["hợp đồng lao động", "part-time", "văn bản"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art14"],
        "expected_answer_points": ["Quy định về hình thức hợp đồng lao động"],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "expected_citation_required": True,
            "notes": "Test question",
        },
    }


class TestBenchmarkSchemaValidity:
    def test_schema_valid_draft_2020_12(self, schema_and_validator):
        schema, validator = schema_and_validator
        assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
        # check_schema raises SchemaError if invalid
        Draft202012Validator.check_schema(schema)

    def test_sample_file_valid(self, schema_and_validator, known_chunks):
        _, validator = schema_and_validator
        sample_path = Path("tests/benchmarks/benchmark_150_questions.sample.json")
        assert sample_path.exists()
        with open(sample_path, "r", encoding="utf-8") as f:
            sample_data = json.load(f)
        assert isinstance(sample_data, list)
        assert len(sample_data) >= 1
        for q in sample_data:
            is_valid, errors, _ = validate_single_question(q, validator, known_chunks)
            assert is_valid, f"Sample validation failed with errors: {errors}"

    def test_benchmark_150_questions_file_valid(self):
        res = validate_benchmark_dataset(
            benchmark_path=DEFAULT_BENCHMARK_PATH,
            schema_path=DEFAULT_SCHEMA_PATH,
            chunks_path=DEFAULT_CHUNKS_PATH,
        )
        assert res["success"] is True, f"Benchmark dataset validation failed: {res.get('errors')}"
        assert res["total_questions"] == 150
        assert len(res["duplicate_ids"]) == 0
        # Check all 3 domains have exactly 50 questions
        assert res["domain_counts"] == {"lao_dong": 50, "giao_duc": 50, "thue_tro": 50}
        # Check all 3 question types match the 60/60/30 distribution
        assert res["type_counts"] == {"direct": 60, "scenario": 60, "negative": 30}


class TestQuestionTypeConstraint:
    """
    Ensures question_type only accepts single enum: 'direct', 'scenario', 'negative'
    and rejects pipe-delimited strings like 'direct | scenario | negative'.
    """

    def test_valid_question_types(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        for qtype in ["direct", "scenario"]:
            q = copy.deepcopy(valid_question_template)
            q["question_type"] = qtype
            assert validator.is_valid(q)

        # negative question type requires answerable=False
        q_neg = copy.deepcopy(valid_question_template)
        q_neg["question_type"] = "negative"
        q_neg["answerable"] = False
        assert validator.is_valid(q_neg)

    def test_reject_pipe_delimited_question_type(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "direct | scenario | negative"
        assert not validator.is_valid(q)
        errors = list(validator.iter_errors(q))
        assert any("is not one of" in err.message for err in errors)

    def test_reject_arbitrary_question_type(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "multiple_choice"
        assert not validator.is_valid(q)


class TestDomainAndIdConsistency:
    def test_id_regex_pattern(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        invalid_ids = ["LD-001", "LD001", "LD_1", "LD_01", "LD_0001", "LAW_001", "ld_001"]
        for bad_id in invalid_ids:
            q = copy.deepcopy(valid_question_template)
            q["id"] = bad_id
            assert not validator.is_valid(q), f"ID '{bad_id}' should have been rejected by regex pattern"

        valid_ids = ["LD_001", "GD_042", "TT_150"]
        for good_id in valid_ids:
            q = copy.deepcopy(valid_question_template)
            q["id"] = good_id
            # Also align domain for regex + domain validation
            if good_id.startswith("GD"):
                q["domain"] = "giao_duc"
            elif good_id.startswith("TT"):
                q["domain"] = "thue_tro"
            assert validator.is_valid(q), f"ID '{good_id}' should be valid"

    def test_domain_prefix_mismatch_detected(self, schema_and_validator):
        _, validator = schema_and_validator
        # LD prefix with wrong domain
        bad_q = {
            "id": "LD_001",
            "domain": "giao_duc",  # Mismatched!
            "question_type": "direct",
            "question": "Sinh viên làm thêm part-time có bắt buộc phải ký hợp đồng lao động không?",
            "ground_truth_answer": "Theo điều 14...",
            "ground_truth_articles": [{"law_id": "45/2019/QH14", "article_number": 14}],
            "keywords": ["hợp đồng"],
            "relevant_chunk_ids": [],
            "expected_answer_points": ["Nội dung"],
            "answerable": True,
            "evaluation_metadata": {"source_status": "verified", "difficulty": "easy"},
        }
        is_valid, errors, _ = validate_single_question(bad_q, validator)
        assert not is_valid
        assert any("Prefix mismatch" in err for err in errors)


class TestRelevantChunkIds:
    def test_duplicate_chunk_ids_rejected(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["relevant_chunk_ids"] = ["labor_45_2019_qh14_art14", "labor_45_2019_qh14_art14"]
        assert not validator.is_valid(q)
        errors = list(validator.iter_errors(q))
        assert any("has non-unique elements" in err.message for err in errors)

    def test_nonexistent_chunk_id_detected_against_corpus(
        self, schema_and_validator, valid_question_template, known_chunks
    ):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["relevant_chunk_ids"] = ["non_existent_fake_chunk_12345"]
        is_valid, errors, _ = validate_single_question(q, validator, known_chunk_ids=known_chunks)
        assert not is_valid
        assert any("Corpus mismatch" in err for err in errors)

    def test_actual_seed_chunks_all_exist_in_corpus(self, known_chunks):
        with open(DEFAULT_BENCHMARK_PATH, "r", encoding="utf-8") as f:
            questions = json.load(f)
        for q in questions:
            for cid in q.get("relevant_chunk_ids", []):
                assert cid in known_chunks, f"Chunk ID '{cid}' from question {q['id']} does not exist in legal_chunks.jsonl"


class TestEvaluationMetadata:
    def test_required_metadata_fields(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        # Missing difficulty
        q = copy.deepcopy(valid_question_template)
        del q["evaluation_metadata"]["difficulty"]
        assert not validator.is_valid(q)

        # Missing source_status
        q2 = copy.deepcopy(valid_question_template)
        del q2["evaluation_metadata"]["source_status"]
        assert not validator.is_valid(q2)

    def test_invalid_metadata_enums(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["evaluation_metadata"]["difficulty"] = "super_hard"
        assert not validator.is_valid(q)

        q2 = copy.deepcopy(valid_question_template)
        q2["evaluation_metadata"]["source_status"] = "pending_approval"
        assert not validator.is_valid(q2)

    def test_additional_properties_forbidden_in_metadata(
        self, schema_and_validator, valid_question_template
    ):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["evaluation_metadata"]["extra_meta"] = "not_allowed"
        assert not validator.is_valid(q)


class TestNegativeQuestionSemantics:
    def test_negative_question_must_be_unanswerable(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "negative"
        q["answerable"] = True  # Conflict!
        q["evaluation_metadata"]["negative_type"] = "out_of_scope"
        q["relevant_chunk_ids"] = []
        is_valid, errors, _ = validate_single_question(q, validator)
        assert not is_valid
        assert any("question_type is 'negative' but answerable is True" in err for err in errors)

    def test_direct_question_must_be_answerable(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "direct"
        q["answerable"] = False  # Conflict!
        is_valid, errors, _ = validate_single_question(q, validator)
        assert not is_valid
        assert any("question_type is 'direct' but answerable is False" in err for err in errors)

    def test_negative_subtypes_out_of_scope(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "negative"
        q["answerable"] = False
        q["evaluation_metadata"]["negative_type"] = "out_of_scope"
        q["relevant_chunk_ids"] = []
        is_valid, errors, _ = validate_single_question(q, validator)
        assert is_valid

        # out_of_scope with non-empty chunks should fail
        q_bad = copy.deepcopy(q)
        q_bad["relevant_chunk_ids"] = ["labor_45_2019_qh14_art14"]
        is_valid_bad, errors_bad, _ = validate_single_question(q_bad, validator)
        assert not is_valid_bad
        assert any("Out-of-scope error" in err for err in errors_bad)

    def test_negative_subtypes_insufficient_info(self, schema_and_validator, valid_question_template, known_chunks):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "negative"
        q["answerable"] = False
        q["evaluation_metadata"]["negative_type"] = "insufficient_info"
        q["relevant_chunk_ids"] = ["labor_45_2019_qh14_art102", "labor_45_2019_qh14_art127"]
        is_valid, errors, _ = validate_single_question(q, validator, known_chunk_ids=known_chunks)
        assert is_valid

    def test_direct_question_forbids_negative_type(self, schema_and_validator, valid_question_template):
        _, validator = schema_and_validator
        q = copy.deepcopy(valid_question_template)
        q["question_type"] = "direct"
        q["evaluation_metadata"]["negative_type"] = "out_of_scope"
        is_valid, errors, _ = validate_single_question(q, validator)
        assert not is_valid
        assert any("must not specify negative_type" in err for err in errors)

    def test_multi_chunk_exhaustiveness_for_complex_questions(self, known_chunks):
        with open(DEFAULT_BENCHMARK_PATH, "r", encoding="utf-8") as f:
            questions = {q["id"]: q for q in json.load(f)}

        # Direct questions requiring multiple articles (e.g., LD_002 has Art 24, 25, 26)
        assert len(questions["LD_002"]["relevant_chunk_ids"]) >= 3
        # LD_021 is a multi-step labor scenario (Art 24, 26, Decree 12 Art 17, Decree 74 Art 3)
        assert len(questions["LD_021"]["relevant_chunk_ids"]) >= 4
        # TT_021 is a multi-step housing scenario (Housing Law Art 172, Civil Code Art 328, 418)
        assert len(questions["TT_021"]["relevant_chunk_ids"]) >= 3
        # GD_022 is an education scenario (Education Law Art 85, Circular 10 Arts 14, 15)
        assert len(questions["GD_022"]["relevant_chunk_ids"]) >= 3


class TestDatasetLevelIntegrity:
    def test_duplicate_question_id_rejection(self, tmp_path):
        dup_file = tmp_path / "dup_bench.json"
        with open(DEFAULT_BENCHMARK_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Duplicate the first element
        data.append(copy.deepcopy(data[0]))
        with open(dup_file, "w", encoding="utf-8") as f:
            json.dump(data, f)

        res = validate_benchmark_dataset(dup_file, DEFAULT_SCHEMA_PATH, DEFAULT_CHUNKS_PATH)
        assert res["success"] is False
        assert "LD_001" in res["duplicate_ids"]
        assert any("Duplicate question ID" in err for err in res["errors"])
