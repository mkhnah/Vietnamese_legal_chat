# Literature search plan — chưa khảo sát paper

SCIENTIFIC NOVELTY: NOT_ESTABLISHED. Lần chạy này không mở paper/web, vì deliverable là kế hoạch khảo sát; không có citation/DOI/tác giả/kết quả nào được suy đoán.

| Nhóm | Search strings dự kiến | Câu hỏi trích xuất |
|---|---|---|
| Vietnamese Legal QA | Vietnamese legal question answering; hỏi đáp pháp luật tiếng Việt; Vietnamese legal benchmark | Corpus/snapshot, student-life scope, approval và leakage |
| Legal IR | legal passage retrieval; statute retrieval benchmark | Gold granularity, source spans, negatives |
| Structure-aware chunking | structure aware chunking RAG; semantic vs recursive chunking legal documents | Boundaries, intro/exception preservation, baseline fairness |
| Hierarchical retrieval | hierarchical legal retrieval; parent child retrieval statutes | Parent restoration, cross-reference resolution, budget accounting |
| Hybrid retrieval | dense sparse retrieval reciprocal rank fusion Vietnamese | Tokenization, fusion params, IDs, filtering |
| RAG | retrieval augmented generation controlled chunking experiments | Context budget, generation controls, source-grounded metrics |
| Evidence-grounded Legal QA | legal evidence grounded generation citation faithfulness | Claim/facet/citation rubrics, abstention |
| Evaluation | legal QA evaluation canonical evidence spans paired bootstrap | Independence, human review, cluster dependence |

Nguồn tìm dự kiến: ACL Anthology, arXiv, proceedings/publisher chính thức, author repositories và Vietnamese academic repositories. Search engine chỉ discovery; mọi claim phải đọc full text primary source. Ghi exact query, ngày, filters, results screened, inclusion/exclusion reasons; dedup DOI/title/preprint versions. Snowball backward/forward sau khi tìm được bài thật.

Extraction table: verified title/authors/year/venue/URL; peer-reviewed/preprint; language/domain; corpus version/licensing; question origin; gold/reviewer provenance; chunk methods; retrieval/embedding; generation model; token budgets; metrics/stats; code/data availability; limitations; closest overlap with proposed contribution. Không xem thiếu code là lý do bỏ bài nếu methods liên quan.

Engineering contribution hiện có: corpus/evidence lineage, source-bound verification và integration. Candidate scientific contribution chỉ là hypothesis: kiểm soát canonical evidence và context budget để đo structure+hybrid cho student-life Vietnamese legal QA. Chỉ định novelty sau khi so nearest prior work; kết quả âm nhưng tái lập và benchmark tốt vẫn có giá trị nghiên cứu.
