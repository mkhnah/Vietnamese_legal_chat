# Pilot source selection

Tính lại từ authoritative approved-only projection, không coi1.117là training-ready. Eligible nghĩa là đủ technical/scoped-generation filters của pilot này, không human/legal approval.

| Metric | Actual |
| --- | --- |
| total_corpus_records | 1545 |
| approved_only_records | 1540 |
| original_blocklist | 414 |
| minimum_accepted_protection | 423 |
| effective_protected_source_ids | 437 |
| protected_ids_intersect_approved | 437 |
| historical_upper_bound_after_423 | 1117 |
| upper_bound_after_effective_protection | 1103 |
| actual_eligible_scoped_sources | 201 |
| excluded_sources | 442 |
| deferred_sources | 902 |
| selected_primary_sources | 11 |
| required_external_dependency_sources | 0 |
| contextual_distinct_extra_sources | 0 |
| distinct_source_union | 11 |

Ngoài protected set, năm source metadata identity NEEDS_REVIEW bị excluded, không nằm trong approved-only. Source deferred inventory không bị xóa khỏi corpus/RAG. `source_eligibility_inventory.json` giữ đủ1.545 rows với reasons/features; selection/config/rationales lưu riêng. Mọi eligible source đã qua declared lexical guard, chưa certified globally alias-free.

| Selected ID | Document/domain | Features / rationale |
| --- | --- | --- |
| DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564 | 91/2015/QH13 / housing | {"clauses": 3, "conditions": true, "cross_reference_complexity": 0, "document": "91/2015/QH13", "domain": "housing", "exceptions": true, "hierarchy_depth": 5, "numeric": true, "points": 2, "rights": true, "words": 96} |
| DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62 | 45/2019/QH14 / labor | {"clauses": 3, "conditions": true, "cross_reference_complexity": 0, "document": "45/2019/QH14", "domain": "labor", "exceptions": false, "hierarchy_depth": 3, "numeric": true, "points": 6, "rights": true, "words": 253} |
| DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57 | 43/2019/QH14 / education | {"clauses": 2, "conditions": false, "cross_reference_complexity": 0, "document": "43/2019/QH14", "domain": "education", "exceptions": false, "hierarchy_depth": 4, "numeric": true, "points": 0, "rights": true, "words": 46} |
| DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118 | 27/2023/QH15 / housing | {"clauses": 4, "conditions": false, "cross_reference_complexity": 0, "document": "27/2023/QH15", "domain": "housing", "exceptions": false, "hierarchy_depth": 4, "numeric": true, "points": 0, "rights": false, "words": 55} |
| DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74 | 145/2020/NĐ-CP / labor | {"clauses": 3, "conditions": true, "cross_reference_complexity": 0, "document": "145/2020/NĐ-CP", "domain": "labor", "exceptions": false, "hierarchy_depth": 4, "numeric": true, "points": 0, "rights": false, "words": 98} |
| DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17 | 81/2021/NĐ-CP / education | {"clauses": 0, "conditions": true, "cross_reference_complexity": 0, "document": "81/2021/NĐ-CP", "domain": "education", "exceptions": false, "hierarchy_depth": 4, "numeric": false, "points": 0, "rights": false, "words": 103} |
| DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346 | 91/2015/QH13 / housing | {"clauses": 0, "conditions": true, "cross_reference_complexity": 0, "document": "91/2015/QH13", "domain": "housing", "exceptions": false, "hierarchy_depth": 6, "numeric": false, "points": 0, "rights": true, "words": 53} |
| DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77 | 45/2019/QH14 / labor | {"clauses": 0, "conditions": false, "cross_reference_complexity": 0, "document": "45/2019/QH14", "domain": "labor", "exceptions": false, "hierarchy_depth": 4, "numeric": true, "points": 0, "rights": true, "words": 56} |
| DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106 | 43/2019/QH14 / education | {"clauses": 0, "conditions": false, "cross_reference_complexity": 0, "document": "43/2019/QH14", "domain": "education", "exceptions": false, "hierarchy_depth": 4, "numeric": false, "points": 0, "rights": false, "words": 32} |
| DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187 | 27/2023/QH15 / housing | {"clauses": 2, "conditions": true, "cross_reference_complexity": 0, "document": "27/2023/QH15", "domain": "housing", "exceptions": false, "hierarchy_depth": 4, "numeric": true, "points": 0, "rights": true, "words": 104} |
| DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76 | 145/2020/NĐ-CP / labor | {"clauses": 0, "conditions": false, "cross_reference_complexity": 0, "document": "145/2020/NĐ-CP", "domain": "labor", "exceptions": false, "hierarchy_depth": 4, "numeric": false, "points": 0, "rights": true, "words": 72} |

Actual used union là11 nguồn;0external dependencies; parent unit contexts nằm cùng source. Bổ sung bảo vệ từ423→437 theo links thật (regression-only/exact/near derivatives) lưu trong pilot_holdout_protection_set.json; không biến thành global frozen closure. Scope phương ánA Điều57 với38train samples được giữ protected; target NĐ81 Điều31 có2validation samples không bị hiểu nhầm required cho IDENTIFY; v1 exposure và unknown base-model/semantic exposure vẫn ghi rõ. Các historical fixtures Điều41/101/450/scope point chỉ dùng tests, không được chọn vào pilot.
