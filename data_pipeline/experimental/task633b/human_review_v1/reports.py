from .common import *

def table(headers,rows):
    cell=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+''.join('| '+' | '.join(cell(v) for v in row)+' |\n' for row in rows)

def run():
    s=read(DATA/'review_summary.json');rows=lines(DATA/'bound_human_reviews.jsonl');receipt=read(DOCS/'IMPORT_VERIFICATION.json')
    arms=table(['Arm','Reviews','ACCEPT','NEEDS_CORRECTION','Overall0 /1 /2'],[[g,a['reviewed_outputs'],a['decisions'].get('ACCEPT',0),a['decisions'].get('NEEDS_CORRECTION',0),' / '.join(str(a['overall_quality_counts'].get(str(i),0)) for i in range(3))] for g,a in s['by_arm'].items()])
    rubric=table(['Rubric','Score0','Score1','Score2','NA','Applicable denominator'],[[k,v['score_0'],v['score_1'],v['score_2'],v['NA'],v['applicable_denominator']] for k,v in s['rubric_distributions'].items()])
    accepted=table(['Request','Context','Original output digest'],[[r['request_id'],r['blind_context_id'],r['original_record_digest']] for r in rows if r['raw_human_record']['decision']=='ACCEPT'])
    report=f'''# Task633B — Imported generation human review

**IMPORT PASS24/24 saved context reviews:4 ACCEPT,20 NEEDS_CORRECTION.** Đây là reviewer-submitted pilot assessment, authenticated_approval=false và training_export_eligible=false như file gốc; không tự cấp approval/Gold/training authority.

Source JSON SHA256 `{REVIEW_PIN}`,34.463 bytes, raw copy byte-identical. Version `task633b-finalization-blind-1`, dataset digest `113a3f1d94cdf3e9673aa09b59b2e2b97eb2a35052df8e15a3b920bbe51bcc0a`. Strict envelope/rubric/decision/calendar/timezone/inventory checks PASS. Bind private24 contexts về đúng4 questions×6 arms, raw answers/input evidence/citations và original output record/request/run/session digests. Không sửa reviewer spacing, timestamps, rationale, typos hoặc scores; các chuỗi như “Copy để dán” trong rationale là dữ liệu, không là instructions.

## Observed pilot ratings

{arms}

{rubric}

Scores0/1/2 là ordinal rubric, NA **không** biến thành0. Với unsupported_claims/contradictions,2 nghĩa không phát hiện vấn đề theo scope reviewer. Legal correctness/completeness được chấm theo reference có thể thấp ngay khi no-context abstention là hợp lý; không dùng score thấp ởG0 để ép model trả lời không có nguồn. Chỉ24/144 outputs có review,120 còn lại chưa semantic review. Pilot purposive4 questions/4 document families, không là144 independent samples hoặc population legal-accuracy estimate.

## ACCEPT records

{accepted}

Ba accepts là câu NĐ81 ởG1/G2/G5; accept còn lại là rental-return ởG5. ACCEPT chỉ cho đúng output/context này, không tự chuyển sang outputs/contexts khác hoặc reference/training data.

## Evidence from the submitted assessments

- Cả6 outputs của câu clarification thử việc đều NEEDS_CORRECTION. Reviewer nêu thiếu câu hỏi làm rõ, chọn ngưỡng chưa đủ dữ kiện hoặc trả lời lạc sang tiền lương thử việc. Oracle G5 vẫn trả lời60 ngày thay vì hỏi thông tin công việc/hợp đồng.
- Cả6 outputs của câu thời hạn xử lý bảo lưu đều NEEDS_CORRECTION. Reviewer nêu nhầm bảo lưu học tập với bảo lưu quyền sở hữu ở retrieved arms; G2/G4 nêu khoảng3 tháng, G5 nêu khoảng15 ngày dù không có quy chế trường. Đây là reviewer assessment trên snapshot; giả thuyết vì sao model lấy số từ điều luật chưa được thực nghiệm nhân quả xác nhận.
- NĐ81 G3/G4 có legal_correctness=2 và completeness=2, nhưng evidence_faithfulness=0, citation_correctness=0, overall=1. Reviewer không chấp nhận Article19 cross-reference cùng citations thừa/whitespace span như grounding đủ theo rubric. Giữ nguyên phát hiện alternative-support trước đây là proposed-only; không đổi primary canonical coverage hoặc kết luận mọi cross-reference pháp lý đều không đủ.
- Rental-return G1–G4 được reviewer ghi nhận actor/exception-scope confusion, trộn điều khoản khác, lặp và raw JSON bị cắt; G5 được ACCEPT. G0 có abstention hợp lý nhưng overall1 theo reference-based assessment. Không biến toàn bộ20 NEEDS_CORRECTION thành20 confirmed hallucinations.

Các kết luận trên **được quy thuộc reviewer cung cấp**, không là independent second-review/current-law certification. Technical primary của144 outputs vẫn giữ16 parse failures/5 technical citation failures/4 truncations. Pilot gồm7 raw parse failures và2 primary citation failures; review đọc raw answer vẫn được giữ, không regenerate/repair để làm đẹp kết quả.

## Rating consistency — cần adjudication trước comparative conclusions

Có **2 exact-model-content groups** có scores khác: G1/G3 ở câu thời hạn bảo lưu;G2/G4 ở câu trả tài sản thuê. Same question/raw answer/model messages/evidence references, nhưng metadata provenance có thể khác. Cả hai cặp đều cùng decision NEEDS_CORRECTION;4 ACCEPT và20 corrections không bị thay đổi bởi khác biệt này.

[ADJUDICATION_NOTES.md](ADJUDICATION_NOTES.md) giữ từng score gốc. Không tự copy/average/normalize scores để giải quyết. Import vẫn PASS vì file hợp lệ; arm ranking/effect sizes và training-label approval chưa được kết luận. Chỉ khi cần khóa comparative semantic metrics mới cần reviewer adjudicate đúng các rubric cells đã liệt kê; không cần review lại24 references hoặc toàn bộ24 outputs.

[Error-to-SFT update](SFT_V2_REVIEW_UPDATE.md) dùng review làm evidence cho objectives, không xuất training samples. Strict legacy/Gold gate vẫn BLOCKED theo parent audit; không bypass, không train hoặc mở training export. Benchmark độc lập và approved data/backward smoke/token budget vẫn thiếu.
'''
    write(DOCS/'HUMAN_REVIEW_REPORT.md',report.encode())
    notes='''# Adjudication notes — retain submitted ratings

Import không bị chặn bởi các khác biệt này: schema và payload bindings đều hợp lệ. Đây là intra-review consistency flags, không phải bằng chứng identity/process không hợp lệ. Không sửa raw JSON hoặc tự quyết reviewer nào đúng. Không gộp các contexts khác nhau chỉ vì answer giống.

Chỉ liệt kê nhóm có **same question + raw answer + exact model messages + evidence references**. Các provenance/chunk metadata không dùng làm câu hỏi hoặc bằng chứng model có thể vẫn khác. Trước khi dùng arm-level ordinal comparison để claim hiệu quả, reviewer cần giữ hoặc revise/adjudicate các cells bên dưới vào **một receipt mới** có parent review SHA và rationale; không ghi đè export này.

'''
    for i,group in enumerate(s['identical_content_rating_discrepancies'],1):
        notes+=f"## Group{i}\n\n"+table(['Record','Request','Blind context'],[[j+1,rid,cid] for j,(rid,cid) in enumerate(zip(group['request_ids'],group['blind_context_ids']))])+'\n'
        notes+=table(['Rubric']+['Record'+str(j+1) for j in range(len(group['request_ids']))],[[key]+vals for key,vals in group['differing_scores'].items()])+'\n'
    notes+='''Cả hai groups đều giữ NEEDS_CORRECTION ở mọi record. Không có automatic rejection của submitted reviews, không đòi review lại references và không tự tạo adjudication/human approval. Trước adjudication, báo cáo chỉ mô tả raw submitted distributions với limitation này.
'''
    write(DOCS/'ADJUDICATION_NOTES.md',notes.encode())
    return {'reviewed':24,'accept':4,'needs_correction':20,'adjudication_groups':2}
if __name__=='__main__':print(canonical(run()).decode())
