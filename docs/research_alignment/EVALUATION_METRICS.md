# Metric definitions và denominator

Ký hiệu: Q là tập câu đủ Gold đã seal; Gq là tập gold evidence units canonical không trùng, mỗi unit định bằng source ID/hash/spans, có alternative bundles được reviewer chỉ rõ; Rq,K là ranked chunks. Uq,K là union spans cùng nguồn thực truy xuất; Cq,B là context đã pack và restore tại budgetB. Một gold unit được retrieved khi toàn bộ span cần thiết nằm trong union (không tính chỉ khớp Điều). Báo cả chunk-only và post-restoration; partial coverage chỉ được tính ở metric fractional dưới đây.

| Metric | Công thức / quy tắc |
|---|---|
| Recall@K | Số gold units fully covered bởi Uq,K / số Gq; macro trên answerable có Gq xác định. Alternative bundles: tối đa coverage của một bundle hoàn chỉnh được định trước, không gom tùy ý các mảnh khác bundle |
| Precision@K | Số returned chunks có positive overlap với required gold spans / số chunks thực trả trong topK. Empty result=0 cho answerable; báo số returned và P@K padded (#relevant/K) bổ sung. Vì granularity khác nhau, không dùng một mình để kết luận |
| MRR@K | Mean 1/rank đầu tiên chunk có required-span overlap, không hit=0; công bố overlap criterion; không đồng nghĩa complete evidence |
| nDCG@K | Chunk diagnostic: rel=0 không overlap,1 partial gold unit,2 fully contains ≥1 unit; DCG=Σ(2^rel−1)/log2(i+1); IDCG sort toàn chunk universe của variant theo cùng qrels. IDCG=0→N/A và count. Method-dependent granularity nên chỉ secondary; canonical coverage là primary |
| Canonical evidence coverage | Tổng độ dài giao U với union required spans / tổng độ dài union required spans, tính Unicode codepoints cùng source; dedup overlaps, macro per question. Primary dùng Cq,2048. Alternatives chấm theo một admissible bundle, log selected bundle |
| Complete required-facet retrieval | Mean indicator mọi facet có ít nhất một complete admissible evidence bundle trong context; unknown dependency→UNKNOWN, không 1 |
| Context token efficiency | Số tokens context nằm trong gold source-span intersections / tất cả context tokens thực. Offset-map generation tokenizer; header/repeated context tính denominator, numerator dedup canonical evidence; báo useful evidence tokens/1.000 input tokens và provenance map |

Retrieval trên unanswerable/clarification báo riêng (appropriate empty/insufficient evidence và irrelevant retrieval rate), không gán denominator G=0 thành Recall1. Precision/nDCG gold chỉ có required evidence sẽ đánh giá conservative, không gọi mọi đoạn ngoài Gold là sai luật; reviewer có thể thêm alternate evidence trước seal.

Generation reviewers chấm blind system identity, dựa trên snapshot/Gq/facets, có adjudication. Atomize claims với spans output và links citation. Không dùng AI judge như expert oracle.

| Metric | Scoring rubric / denominator |
|---|---|
| Legal correctness | Per answer0=ít nhất một lỗi trọng yếu về chủ thể/điều kiện/ngưỡng/kết luận;1=đúng một phần, không lỗi trọng yếu nhưng có lỗi nhỏ;2=mọi khẳng định/kết luận pháp lý đúng trong scope. Mean score/2 trên câu chấm được; completeness chấm riêng để đáp án ngắn không che thiếu sót |
| Answer completeness | Required facets được diễn đạt đúng/total required facets; đúng từng phần có0,5 chỉ nếu rubric facet ghi rõ trước; false facet=0; macro answer |
| Citation correctness | Số claim-citation links đúng định danh, tồn tại và thực sự support claim / tổng links được nêu. Không citation→N/A precision, citation coverage=0 nếu có claim cần cite. Coverage=số legal claims có citation đúng / total legal claims cần cite |
| Evidence faithfulness | Supported atomic legal claims / tất cả claims đã adjudicate; SUPPORT cần evidence entailment, không chỉ quote match |
| Unsupported claim rate | UNSUPPORTED claims / adjudicated claims; thiếu evidence, kể cả có thể đúng ngoài corpus. CONTRADICTED báo riêng, không double count |
| Contradiction rate | CONTRADICTED claims / adjudicated claims; thêm tỷ lệ answers có ≥1 contradiction |
| Abstention accuracy | Correct abstain/non-abstain decision / questions có answerability reviewed; báo balanced accuracy, unanswerable recall và false-abstention rate trên answerable; NEEDS_CLARIFICATION đánh giá riêng |
| Clarification appropriateness | 0=kết luận vô căn cứ/hỏi sai;1=hỏi một phần relevant facts;2=hỏi đủ facts cần thiết, không kết luận vượt dữ kiện. Mean/2 trên clarification-required; false clarification rate trên câu answerable |

Không có claims: faithfulness/rates N/A; không mặc định1. UNKNOWN review giữ null; công bố n_adjudicated/n_total và unknown count. Với M claims, s supported,u unsupported,c contradicted,x unknown: báo rates trên s+u+c cùng bounds supported s/M…(s+x)/M; không gộp unknown vào đúng/sai. Missing required facet đã biết là thiếu completeness, khác với chưa đủ bằng chứng để reviewer quyết định. Lỗi hệ thống không phải semantic UNKNOWN.

Chunking metrics trên cùng source universe, annotation set cố định: structural preservation = số annotated units được giữ trọn trong ≥1 chunk / annotated units; parent-context preservation = child bundles có đủ required parent spans trong context / children cần parent; condition/exception preservation = annotated relations có cả rule và condition/exception đầy đủ / relations reviewed. Chunk redundancy = (tổng số source characters occurrence qua chunks − số distinct source characters)/distinct source characters, headers riêng. Fragmentation = mean số chunks tối thiểu để cover mỗi gold unit, kèm tỷ lệ units cần>1. Evidence coverage toàn index = source spans covered/total admitted source spans; full corpus phải1. Chưa có annotations cho relation thì N/A, không dùng keyword counts thay chứng nhận semantics.

Performance: retrieval latency từ nhận query đến ranked results (embedding+BM25+fusion; rerank riêng); E2E đến output cuối, gồm context packing/model; seconds mean/p50/p95 trên successful timed requests, failure count riêng. Index size=bytes disk từng collection/artifact và tổng; memory=peak RSS CPU, GPU=peak allocated/reserved plus device monitor nếu hỗ trợ; build time=wall-clock từ source read đến index ready, embed/cache policies khai báo. Cost=API input/output tokens×đơn giá tại run hoặc local compute seconds×rate giả định ghi rõ; không coi local inference miễn phí. Token distribution ghi tokenizer, mean và percentiles; overlap ghi realized spans/token duplicates, không chỉ config.

BLEU/ROUGE/loss chỉ optional descriptive, không bằng chứng duy nhất của legal correctness. Không sửa metric sau khi nhìn test để tăng điểm.
