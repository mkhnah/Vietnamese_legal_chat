"""Reuse the Task631 offline workspace with five digest-bound, multi-source revisions."""
from .common import *


def build(revisions):
    original=(ROOT/'docs/task73_remediation/v2/task631/development_review.html').read_text()
    markup=original.split('<script type="application/json" id="dataset">')[0]
    markup=markup.replace('Task 6.31 · Development review','Task 6.32 · Five revision review')
    markup=markup.replace('Đối chiếu câu hỏi development','Review 5 bản sửa development')
    markup=markup.replace('Đề xuất AI · chưa Gold · chưa human review. Không yêu cầu review lại 70 SFT candidates.',
                          '5 payload mới · chưa human review · chưa Gold. Không cần review lại 19 câu đã accepted và không thay đổi.')
    extra='''<section><h2>Bản gốc và yêu cầu sửa</h2><h3>Câu hỏi gốc</h3><p id="original_question"></p>
<h3>Reference answer gốc</h3><p id="original_answer"></p><h3>Comment của người review</h3><p id="comment"></p>
<h3>Before / after diff</h3><pre id="diff"></pre><small id="parent"></small></section>'''
    markup=markup.replace('<section><h2 id="question">',extra+'<section><h2 id="question">')
    markup=markup.replace('Required facets · điều kiện và ngoại lệ cần đối chiếu','Required facets mới · cần review cả evidence mapping')
    script=(Path(__file__).with_name('review.js')).read_text()
    data={'questions':revisions,'dataset_digest':digest(revisions)}
    raw=markup+'<script type="application/json" id="dataset">'+canonical(data).decode().replace('<','\\u003c')+'</script><script>'+script+'</script></html>'
    write_bytes(DOCS/'revision_review.html',raw.encode())
    publish(DATA/'revisions/workspace_dataset.json',data)
    return DOCS/'revision_review.html'
