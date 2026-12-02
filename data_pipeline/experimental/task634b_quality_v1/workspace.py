import re
from .common import *
def build():
    data=read(DATA/'review_dataset.json')
    html=(PARENT/'BENCHMARK_REVIEW.html').read_text().split('<script type="application/json" id="dataset">')[0]
    html=html.replace('<main>','<main id="main">').replace('Benchmark review 634B','Benchmark quality review')
    html=html.replace('<label>Lĩnh vực', '<label>Tìm kiếm<input id="search" placeholder="Từ khóa, mã câu, điều luật, findings"></label><label>Lĩnh vực')
    html=html.replace('<h2 id="question">','<strong id="payload_state"></strong><h2 id="question">')
    html=html.replace('<h2>Exposure và closure</h2>', '<h2>AI-assisted audit</h2><strong id="ai_risk"></strong><pre id="finding"></pre><h3>Cần người review xác nhận</h3><pre id="confirm"></pre><details><summary>Original và proposed revision</summary><pre id="origin"></pre><hr><pre id="proposal"></pre><button id="apply_proposal">Chọn đề xuất này để đối chiếu — chưa ACCEPT</button></details><h2>Exposure và closure</h2>')
    html=html.replace('180 câu hỏi do AI soạn · chưa Gold', '180 original v3 · 66 đề xuất sửa riêng · LOW không phải human-approved · chưa Gold')
    html=html.replace('Đối chiếu benchmark trong một workspace','Review benchmark theo rủi ro')
    html += '<script type="application/json" id="dataset">'+canonical(data).decode().replace('<','\\u003c')+'</script><script>'+(CODE/'review.js').read_text().replace('</script','<\\/script')+'</script></html>'
    write(DOCS/'BENCHMARK_REVIEW.html',html.encode())
    write(DOCS/'workspace_manifest.json',{'version':'task634b-quality-review-1','dataset_digest':data['dataset_digest'],'audit_digest':data['audit_digest'],'proposals_digest':data['proposals_digest'],'html_sha256':sha(DOCS/'BENCHMARK_REVIEW.html'),'js_sha256':sha(CODE/'review.js'),'original_v3_backup_supported':True,'export_name':'task634b_quality_review.json','human_reviews_created':0,'automatic_proposal_selection':False})
if __name__=='__main__':build()
