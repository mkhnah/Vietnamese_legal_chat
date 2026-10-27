"""Regressions for the legal-content errors missed by the original 190 tests."""
import copy
import json
from pathlib import Path
import pytest

from data_pipeline.utils.clean_and_parse_laws import StatutoryTreeParser
from data_pipeline.utils.clean_legal_noise import clean_legal_noise
from data_pipeline.utils.validate_official_corpus import (
    DATA,BASE,read_jsonl,run_validation,validate_source_records,validate_chunks)


@pytest.fixture(scope='module')
def corpus():
    return (read_jsonl(DATA/'02_cleaned/parsed_legal_articles.jsonl'),
            read_jsonl(DATA/'02_cleaned/parsed_legal_supplements.jsonl'),
            read_jsonl(DATA/'03_chunks/legal_chunks.jsonl'))


def test_all_official_artifacts_source_slices_and_chunk_spans(corpus):
    result=run_validation(write=False)
    assert result['success'],result['errors'][:5]
    assert all(result['critical_checks'].values())


@pytest.mark.parametrize('text',['Phần sở hữu riêng','Phần sở hữu chung','Phần còn lại'])
def test_ordinary_part_word_cannot_end_a_provision(text):
    source=f'Điều 2. Giải thích\n19. Định nghĩa trước.\n20. {text} là phần được quy định.\n21. Định nghĩa tiếp theo.\n'
    tree=StatutoryTreeParser(source,'test','Test').parse()
    assert not tree.find_nodes_by_type('PART')
    assert [n.number for n in tree.find_nodes_by_type('CLAUSE')]==['19','20','21']
    assert text in tree.get_all_articles()[0].metadata['source_content']


def test_signature_before_large_single_line_table_does_not_remove_annex():
    source='Điều 1. Ban hành\nNội dung nguyên bản.\nQUY CHẾ\nĐiều 1. Quy tắc\nNội dung quy chế.\nKT. BỘ TRƯỞNG\nTHỨ TRƯỞNG\nTên người ký\nPhụ lục\nTT\tHành vi\tBuộc thôi học\n1\tHành vi thứ nhất\tLần 1\n'
    clean=clean_legal_noise(source)
    assert '1\tHành vi thứ nhất\tLần 1' in clean
    assert 'KT. BỘ TRƯỞNG' not in clean


@pytest.mark.parametrize('mutation',['fraction','reorder','delete_exception','hash','source_id','article_number','source_file','span'])
def test_legal_text_corruption_fails_even_when_old_vocabulary_is_preserved(corpus,mutation):
    articles=corpus[0]
    r=copy.deepcopy(next(r for r in articles if r['law_id']=='81/2021/NĐ-CP' and r['article_number']==20))
    if mutation=='fraction':r['full_content']=r['full_content'].replace('150.000','150.001')
    elif mutation=='reorder':
        lines=r['full_content'].splitlines();lines[-1],lines[-2]=lines[-2],lines[-1];r['full_content']='\n'.join(lines)
    elif mutation=='delete_exception':r['full_content']=r['full_content'].split('\n11.')[0]
    elif mutation=='hash':r['source_hash']='0'*64
    elif mutation=='source_id':r['source_artifacts']=[]
    elif mutation=='article_number':r['article_number']=21
    elif mutation=='source_file':r['cleaned_source_file']='data_pipeline/data/law_metadata.json'
    else:r['source_span']['start_line']=-1
    assert validate_source_records([r])


def test_reordered_or_orphaned_chunks_cannot_pass(corpus):
    articles,supplements,chunks=corpus
    rid=next(c['source_record_id'] for c in chunks if c['total_chunks']>2)
    records=[r for r in articles+supplements if r['record_id']==rid]
    cc=copy.deepcopy([c for c in chunks if c['source_record_id']==rid])
    cc[0]['source_char_span'],cc[1]['source_char_span']=cc[1]['source_char_span'],cc[0]['source_char_span']
    assert validate_chunks(records,cc)


def test_tariff_is_an_annex_with_original_cells_not_a_fabricated_article(corpus):
    articles,supplements,chunks=corpus
    tariff=next(r for r in supplements if r['law_id']=='2699/QĐ-BCT')
    assert tariff['record_type']=='annex'
    rows=tariff['source_tables'][0]['rows']
    assert len(rows)==126
    assert all(len(row)==3 for row in rows)
    assert 'Áp dụng cho người thuê trọ' not in tariff['full_content']
    for c in chunks:
        if c['source_record_id']==tariff['record_id']:
            assert 'MỤC PHỤ LỤC: PL' in c['chunk_header']
            assert 'ĐIỀU PL' not in c['chunk_header']


def test_current_law_and_expert_status_are_not_inferred_from_hashes(corpus):
    for r in corpus[0]+corpus[1]:
        assert r['current_law_eligible'] is False
        assert r['source_verification']['independent_legal_review'] is False
    metadata={m['document_number']:m for m in json.loads((DATA/'law_metadata.json').read_text())}
    for lid in ['12/2022/NĐ-CP','74/2024/NĐ-CP','81/2021/NĐ-CP','97/2023/NĐ-CP','25/2018/TT-BCT','10/2016/TT-BGDĐT']:
        assert metadata[lid]['status']=='Hết hiệu lực'
    assert metadata['27/2023/QH15']['original_effective_date']=='2025-01-01'
    assert metadata['27/2023/QH15']['effective_date']=='2024-08-01'


def test_sft_2500_has_source_provenance_and_excludes_form_templates(corpus):
    path=DATA.parents[1]/'llm_finetuning_serving/data_processing/sft_dataset.jsonl'
    samples=read_jsonl(path)
    assert len(samples)==2500
    ids={r['record_id'] for r in corpus[0]}
    for s in samples:
        m=s['metadata']
        assert m['source_record_id'] in ids
        assert m['source_artifacts'] and m['source_url']
        assert m['source_verification']['status']=='source_compared'
        assert m['source_status']['legal_validity']=='not_independently_verified'
        assert not (m['law_id']=='145/2020/NĐ-CP' and m['is_annex'])
