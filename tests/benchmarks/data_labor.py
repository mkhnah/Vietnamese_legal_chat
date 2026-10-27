"""Snapshot questions rebound to official original sources on 2026-10-26."""

LABOR_QUESTIONS = [{'id': 'LD_001',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Sinh viên làm thêm part-time có bắt buộc phải ký hợp đồng lao động bằng văn bản không?',
  'ground_truth_answer': 'Theo Điều 14 và Điều 32 Bộ luật Lao động 2019, làm việc không trọn thời gian vẫn '
                         'giao kết hợp đồng lao động. Hợp đồng bằng văn bản hoặc thông điệp dữ liệu điện tử '
                         'có giá trị như văn bản. Hợp đồng dưới 01 tháng có thể giao kết bằng lời nói, trừ '
                         'các trường hợp tại khoản 2 Điều 18, điểm a khoản 1 Điều 145 và khoản 1 Điều 162 '
                         'được khoản 2 Điều 14 dẫn chiếu; vì vậy không thể chỉ dựa vào tên gọi part-time để '
                         'kết luận hình thức hợp đồng.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 14,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Hợp đồng lao động phải được giao kết bằng văn bản và được '
                                                 'làm thành 02 bản, người lao động giữ 01 bản, người sử dụng '
                                                 'lao động giữ 01 bản, trừ trường hợp quy định tại khoản 2 '
                                                 'Điều này.\n'
                                                 'Hợp đồng lao động được giao kết thông qua phương tiện điện '
                                                 'tử dưới hình thức thông điệp dữ liệu theo quy định của '
                                                 'pháp luật về giao dịch điện tử có giá trị như hợp đồng lao '
                                                 'động bằng văn bản.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-14'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 14,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Hai bên có thể giao kết hợp đồng lao động bằng lời nói đối '
                                                 'với hợp đồng có thời hạn dưới 01 tháng, trừ trường hợp quy '
                                                 'định tại khoản 2 Điều 18, điểm a khoản 1 Điều 145 và khoản '
                                                 '1 Điều 162 của Bộ luật này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-14'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 32,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động thỏa thuận với người sử dụng lao động làm '
                                                 'việc không trọn thời gian khi giao kết hợp đồng lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-32'}],
  'keywords': ['hợp đồng lao động', 'part-time', 'làm thêm', 'văn bản', 'Điều 14', 'Điều 32'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art14', 'labor_45_2019_qh14_art32'],
  'expected_answer_points': ['Part-time vẫn giao kết HĐLĐ theo Điều 32.',
                             'Văn bản hoặc thông điệp dữ liệu điện tử theo khoản 1 Điều 14.',
                             'Dưới 01 tháng có thể bằng lời nói, trừ đủ ba ngoại lệ được khoản 2 Điều 14 dẫn '
                             'chiếu.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung đầy đủ ngoại lệ hình thức tại Điều 14, tránh chỉ nêu người dưới '
                                   '15 tuổi. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_002',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Quy định về thời gian thử việc tối đa và mức tiền lương trong thời gian thử việc theo Bộ luật '
              'Lao động 2019 như thế nào?',
  'ground_truth_answer': 'Theo Điều 25 và Điều 26 Bộ luật Lao động 2019, thời gian thử việc do hai bên thỏa '
                         'thuận nhưng chỉ được thử việc 01 lần đối với một công việc và bảo đảm: không quá '
                         '180 ngày đối với công việc của người quản lý doanh nghiệp; không quá 60 ngày đối '
                         'với công việc có chức danh nghề nghiệp cần trình độ từ cao đẳng trở lên; không quá '
                         '30 ngày đối với công việc cần trình độ trung cấp, công nhân kỹ thuật; và không quá '
                         '06 ngày làm việc đối với công việc khác. Không áp dụng thử việc đối với HĐLĐ có '
                         'thời hạn dưới 01 tháng (khoản 3 Điều 24). Về tiền lương thử việc, do hai bên thỏa '
                         'thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó (Điều 26).',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 24,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Không áp dụng thử việc đối với người lao động giao kết hợp '
                                                 'đồng lao động có thời hạn dưới 01 tháng.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-24'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 25,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Không quá 180 ngày đối với công việc của người quản lý '
                                                 'doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật '
                                                 'Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh '
                                                 'doanh tại doanh nghiệp;\n'
                                                 '2. Không quá 60 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở '
                                                 'lên;\n'
                                                 '3. Không quá 30 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công '
                                                 'nhân kỹ thuật, nhân',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-25'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 26,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 26. Tiền lương thử việc Tiền lương của người lao động '
                                                 'trong thời gian thử việc do hai bên thỏa thuận nhưng ít '
                                                 'nhất phải bằng 85% mức lương của công việc đó.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26'}],
  'keywords': ['thời gian thử việc', 'tiền lương thử việc', '85% mức lương', 'Điều 25', 'Điều 26'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art24', 'labor_45_2019_qh14_art25', 'labor_45_2019_qh14_art26'],
  'expected_answer_points': ['Thời gian thử việc tối đa: 180 ngày (quản lý), 60 ngày (trình độ cao đẳng trở '
                             'lên), 30 ngày (trung cấp), 06 ngày (công việc khác).',
                             'Nguyên tắc chỉ được thử việc một lần đối với một công việc.',
                             'Tiền lương thử việc ít nhất bằng 85% mức lương của công việc đó theo Điều 26.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Gắn thêm căn cứ Điều 24 cho ý không thử việc hợp đồng dưới một tháng. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_003',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Hợp đồng lao động bắt buộc phải bao gồm những nội dung chủ yếu nào theo quy định pháp luật?',
  'ground_truth_answer': 'Theo khoản 1 Điều 21 Bộ luật Lao động 2019, hợp đồng lao động phải có các nội dung '
                         'chủ yếu sau: a) Tên, địa chỉ của người sử dụng lao động và họ tên, chức danh của '
                         'người giao kết; b) Họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, số thẻ '
                         'CCCD/hộ chiếu của người lao động; c) Công việc và địa điểm làm việc; d) Thời hạn '
                         'của hợp đồng lao động; đ) Mức lương theo công việc hoặc chức danh, hình thức trả '
                         'lương, kỳ hạn trả lương, phụ cấp lương và các khoản bổ sung khác; e) Chế độ nâng '
                         'bậc, nâng lương; g) Thời giờ làm việc, thời giờ nghỉ ngơi; h) Trang bị bảo hộ lao '
                         'động; i) Bảo hiểm xã hội, BHYT, BHTN; k) Đào tạo, bồi dưỡng, nâng cao trình độ kỹ '
                         'năng nghề.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 21,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Hợp đồng lao động phải có những nội dung chủ yếu sau đây:\n'
                                                 'a) Tên, địa chỉ của người sử dụng lao động và họ tên, chức '
                                                 'danh của người giao kết hợp đồng lao động bên phía người '
                                                 'sử dụng lao động;\n'
                                                 'b) Họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, số '
                                                 'thẻ Căn cước công dân, Chứng minh nhân dân hoặc hộ chiếu '
                                                 'của người giao kết hợp đồng lao động bên phía người lao '
                                                 'động;\n'
                                                 'c) Công việc và địa điểm làm việc;\n'
                                                 'd) Thời hạn của hợp đồng lao động;\n'
                                                 'đ) Mức',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-21'}],
  'keywords': ['nội dung hợp đồng lao động', 'Điều 21', 'nội dung chủ yếu', 'mức lương', 'thời hạn hợp đồng'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art21'],
  'expected_answer_points': ['Thông tin hai bên; công việc, địa điểm, thời hạn.',
                             'Lương, hình thức/kỳ trả, phụ cấp và khoản bổ sung.',
                             'Nâng bậc/nâng lương; thời giờ làm/nghỉ; bảo hộ; các bảo hiểm.',
                             'Đào tạo/bồi dưỡng/nâng kỹ năng nghề.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung ý nâng lương và đào tạo vào rubric. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_004',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người sử dụng lao động có được quyền giữ bản chính văn bằng, chứng chỉ hoặc giấy tờ tùy thân '
              'của người lao động khi giao kết hợp đồng không?',
  'ground_truth_answer': 'Không. Khoản 1 Điều 17 Bộ luật Lao động 2019 cấm giữ bản chính giấy tờ tùy thân, '
                         'văn bằng, chứng chỉ của người lao động khi giao kết, thực hiện hợp đồng. Điểm a '
                         'khoản 2 Điều 9 Nghị định 12/2022/NĐ-CP quy định khung phạt 20–25 triệu đồng đối '
                         'với cá nhân; khoản 1 Điều 6 quy định tổ chức bị phạt gấp 02 lần, tương ứng 40–50 '
                         'triệu đồng. Điểm d khoản 3 Điều 9 buộc trả lại bản chính đã giữ.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 17,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của '
                                                 'người lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 2,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Giữ bản chính giấy tờ tùy thân, văn bằng hoặc chứng chỉ '
                                                 'của người lao động khi giao kết hoặc thực hiện hợp đồng '
                                                 'lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 6,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Mức phạt tiền quy định đối với các hành vi vi phạm quy '
                                                 'định tại Chương II, Chương III và Chương IV Nghị định này '
                                                 'là mức phạt đối với cá nhân, trừ trường hợp quy định tại '
                                                 'khoản 1, 2, 3, 5 Điều 7; khoản 3, 4, 6 Điều 13; khoản 2 '
                                                 'Điều 25; khoản 1 Điều 26; khoản 1, 5, 6, 7 Điều 27; khoản '
                                                 '8 Điều 39; khoản 5 Điều 41; khoản 1, 2, 3, 4, 5, 6, 7, 8, '
                                                 '9, 10, 11, 12 Điều 42; khoản 1, 2, 3, 4, 5, 6, 7, 8 Điều '
                                                 '43; khoản 1, 2, 3, 4, 5, 6 Điều 45; khoản 3 Điều',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-I::ART-6'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 3,
                             'point': 'd',
                             'annex': None,
                             'supporting_quote': 'Buộc người sử dụng lao động trả lại bản chính giấy tờ tùy '
                                                 'thân; văn bằng; chứng chỉ đã giữ của người lao động đối '
                                                 'với hành vi vi phạm quy định tại điểm a khoản 2 Điều này;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'}],
  'keywords': ['giữ bằng gốc', 'giấy tờ tùy thân', 'văn bằng chứng chỉ', 'Điều 17', 'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art17',
                         'labor_12_2022_n_cp_art9_part1',
                         'labor_12_2022_n_cp_art6',
                         'labor_12_2022_n_cp_art9_part2'],
  'expected_answer_points': ['Cấm giữ bản chính theo Điều 17.',
                             'Khung cá nhân 20–25 triệu; tổ chức 40–50 triệu theo Điều 6.',
                             'Buộc trả lại bản chính theo điểm d khoản 3 Điều 9.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không đưa mức phạt thiếu phân biệt cá nhân/tổ chức và biện pháp chưa gán '
                                   'nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_005',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Theo Nghị định 74/2024/NĐ-CP trong snapshot tháng 08/2024, mức lương tối thiểu theo tháng và '
              'theo giờ tại bốn vùng là bao nhiêu?',
  'ground_truth_answer': 'Theo khoản 1 Điều 3 Nghị định 74/2024/NĐ-CP (văn bản quy định mức lương tối thiểu '
                         'vùng áp dụng từ ngày 01/07/2024 trong cơ sở dữ liệu), mức lương tối thiểu áp dụng '
                         'đối với người lao động làm việc theo hợp đồng lao động tại 4 vùng như sau: Vùng I: '
                         '4.960.000 đồng/tháng (23.800 đồng/giờ); Vùng II: 4.410.000 đồng/tháng (21.200 '
                         'đồng/giờ); Vùng III: 3.860.000 đồng/tháng (18.600 đồng/giờ); Vùng IV: 3.450.000 '
                         'đồng/tháng (16.600 đồng/giờ).',
  'ground_truth_articles': [{'law_id': '74/2024/NĐ-CP',
                             'article_number': 3,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Quy định mức lương tối thiểu tháng và mức lương tối thiểu '
                                                 'giờ đối với người lao động làm việc cho người sử dụng lao '
                                                 'động theo vùng như sau:\n'
                                                 'Vùng\n'
                                                 'Mức lương tối thiểu tháng (Đơn vị: đồng/tháng)\n'
                                                 'Mức lương tối thiểu giờ (Đơn vị: đồng/giờ) Vùng I '
                                                 '4.960.000 23.800 Vùng II 4.410.000 21.200 Vùng III '
                                                 '3.860.000 18.600 Vùng IV 3.450.000 16.600',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_74_2024_ND_CP::ART-3'}],
  'keywords': ['lương tối thiểu vùng', 'Nghị định 74/2024', 'Vùng I', '4.960.000', '01/07/2024'],
  'relevant_chunk_ids': ['labor_74_2024_n_cp_art3'],
  'expected_answer_points': ['Vùng I: 4.960.000 đồng/tháng và 23.800 đồng/giờ.',
                             'Vùng II: 4.410.000 đồng/tháng và 21.200 đồng/giờ.',
                             'Vùng III: 3.860.000 đồng/tháng và 18.600 đồng/giờ.',
                             'Vùng IV: 3.450.000 đồng/tháng và 16.600 đồng/giờ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Giữ đủ tám mức lương đã có; khóa snapshot tại tháng 08/2024. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_006',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Pháp luật quy định thời giờ làm việc bình thường của người lao động trong một ngày và trong '
              'một tuần tối đa là bao nhiêu giờ?',
  'ground_truth_answer': 'Theo Điều 105 Bộ luật Lao động 2019, thời giờ làm việc bình thường không quá 08 '
                         'giờ trong 01 ngày và không quá 48 giờ trong 01 tuần. Người sử dụng lao động có '
                         'quyền quy định thời giờ làm việc theo ngày hoặc theo tuần nhưng phải thông báo cho '
                         'người lao động biết; trường hợp theo tuần thì thời giờ làm việc bình thường không '
                         'quá 10 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần. Nhà nước khuyến khích '
                         'người sử dụng lao động thực hiện tuần làm việc 40 giờ đối với người lao động.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 105,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Thời giờ làm việc bình thường không quá 08 giờ trong 01 '
                                                 'ngày và không quá 48 giờ trong 01 tuần.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-105'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 105,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động có quyền quy định thời giờ làm việc '
                                                 'theo ngày hoặc tuần nhưng phải thông báo cho người lao '
                                                 'động biết; trường hợp theo tuần thì thời giờ làm việc bình '
                                                 'thường không quá 10 giờ trong 01 ngày và không quá 48 giờ '
                                                 'trong 01 tuần.\n'
                                                 'Nhà nước khuyến khích người sử dụng lao động thực hiện '
                                                 'tuần làm việc 40 giờ đối với người lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-105'}],
  'keywords': ['thời giờ làm việc bình thường', 'Điều 105', '8 giờ một ngày', '48 giờ một tuần'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art105'],
  'expected_answer_points': ['Thời giờ làm việc bình thường tối đa 08 giờ/ngày và 48 giờ/tuần theo khoản 1 '
                             'Điều 105.',
                             'Nếu làm việc theo tuần thì tối đa không quá 10 giờ/ngày và 48 giờ/tuần.',
                             'Khuyến khích tuần làm việc 40 giờ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu trực tiếp thời giờ làm việc '
                                   'chuẩn theo Điều 105 BLLĐ.'}},
 {'id': 'LD_007',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Theo Điều 107 Bộ luật Lao động 2019, trong trường hợp làm thêm giờ thông thường, cần điều '
              'kiện gì và giới hạn giờ làm thêm theo ngày, tháng, năm là bao nhiêu?',
  'ground_truth_answer': 'Theo Điều 107 Bộ luật Lao động 2019, người sử dụng lao động được sử dụng người lao '
                         'động làm thêm giờ khi đáp ứng các điều kiện: 1) Phải được sự đồng ý của người lao '
                         'động; 2) Bảo đảm số giờ làm thêm không quá 50% số giờ làm việc bình thường trong '
                         '01 ngày; trường hợp áp dụng thời giờ làm việc theo tuần thì tổng số giờ làm việc '
                         'bình thường và làm thêm không quá 12 giờ trong 01 ngày; không quá 40 giờ trong 01 '
                         'tháng; 3) Bảo đảm số giờ làm thêm không quá 200 giờ trong 01 năm, trừ một số ngành '
                         'nghề, công việc đặc thù được làm thêm không quá 300 giờ trong 01 năm (khoản 3 Điều '
                         '107).',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 107,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động được sử dụng người lao động làm '
                                                 'thêm giờ khi đáp ứng đầy đủ các yêu cầu sau đây:\n'
                                                 'a) Phải được sự đồng ý của người lao động;\n'
                                                 'b) Bảo đảm số giờ làm thêm của người lao động không quá '
                                                 '50% số giờ làm việc bình thường trong 01 ngày; trường hợp '
                                                 'áp dụng quy định thời giờ làm việc bình thường theo tuần '
                                                 'thì tổng số giờ làm việc bình thường và số giờ làm thêm '
                                                 'không quá 12 giờ trong 01 ngày; không quá 40 giờ trong 01 '
                                                 'tháng;\n'
                                                 'c) Bảo đảm',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-107'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 107,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động được sử dụng người lao động làm '
                                                 'thêm không quá 300 giờ trong 01 năm trong một số ngành, '
                                                 'nghề, công việc hoặc trường hợp sau đây:\n'
                                                 'a) Sản xuất, gia công xuất khẩu sản phẩm hàng dệt, may, '
                                                 'da, giày, điện, điện tử, chế biến nông, lâm, diêm nghiệp, '
                                                 'thủy sản;\n'
                                                 'b) Sản xuất, cung cấp điện, viễn thông, lọc dầu; cấp, '
                                                 'thoát nước;\n'
                                                 'c) Trường hợp giải quyết công việc đòi hỏi lao động có '
                                                 'trình độ chuyên môn, kỹ thuật cao mà thị trường lao',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-107'}],
  'keywords': ['làm thêm giờ',
               'Điều 107',
               '40 giờ một tháng',
               '200 giờ một năm',
               'sự đồng ý của người lao động'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art107'],
  'expected_answer_points': ['Bắt buộc phải có sự đồng ý của người lao động.',
                             'Giới hạn: không quá 50% số giờ bình thường/ngày, không quá 40 giờ/tháng.',
                             'Giới hạn năm: không quá 200 giờ/năm, trường hợp đặc biệt tối đa 300 giờ/năm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Giới hạn câu hỏi trong trường hợp làm thêm thông thường của Điều 107. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_008',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Tiền lương làm thêm giờ vào ngày thường, ngày nghỉ hằng tuần và ngày nghỉ lễ, Tết được tính '
              'theo mức tỷ lệ phần trăm như thế nào?',
  'ground_truth_answer': 'Theo Điều 98 Bộ luật Lao động 2019, người lao động làm thêm giờ được trả lương '
                         'tính theo đơn giá tiền lương hoặc tiền lương thực trả theo công việc đang làm như '
                         'sau: a) Vào ngày thường, ít nhất bằng 150%; b) Vào ngày nghỉ hằng tuần, ít nhất '
                         'bằng 200%; c) Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít nhất bằng 300% '
                         '(chưa kể tiền lương ngày lễ, tết, ngày nghỉ có hưởng lương đối với người lao động '
                         'hưởng lương ngày). Trường hợp làm thêm giờ vào ban đêm thì ngoài khoản lương làm '
                         'thêm giờ và phụ cấp làm việc ban đêm (ít nhất 30%), người lao động còn được trả '
                         'thêm 20% tiền lương tính theo đơn giá tiền lương hoặc tiền lương của công việc làm '
                         'vào ban ngày của ngày làm việc đó.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 98,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Người lao động làm thêm giờ được trả lương tính theo '
                                                 'đơn giá tiền lương hoặc tiền lương thực trả theo công việc '
                                                 'đang làm như sau:\n'
                                                 'a) Vào ngày thường, ít nhất bằng 150%;\n'
                                                 'b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%;\n'
                                                 'c) Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít '
                                                 'nhất bằng 300% chưa kể tiền lương ngày lễ, tết, ngày nghỉ '
                                                 'có hưởng lương đối với người lao động hưởng lương ngày.\n'
                                                 '2. Người lao động làm việc vào ban đêm thì được trả thêm '
                                                 'ít',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-98'}],
  'keywords': ['lương làm thêm giờ', 'ngày thường 150%', 'nghỉ hằng tuần 200%', 'lễ tết 300%', 'Điều 98'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art98'],
  'expected_answer_points': ['Ngày thường: ít nhất 150% tiền lương.',
                             'Ngày nghỉ hằng tuần: ít nhất 200% tiền lương.',
                             'Ngày nghỉ lễ, tết: ít nhất 300% tiền lương (chưa tính lương ngày nghỉ có hưởng '
                             'lương).'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bao phủ các khoản về lương ban đêm đã nêu trong đáp án. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_009',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người lao động làm việc trong điều kiện bình thường được hưởng bao nhiêu ngày nghỉ phép hằng '
              'năm và thâm niên được cộng thêm ngày phép như thế nào?',
  'ground_truth_answer': 'Theo khoản 1 Điều 113 Bộ luật Lao động 2019, người lao động làm việc đủ 12 tháng '
                         'cho một người sử dụng lao động trong điều kiện lao động bình thường được nghỉ hằng '
                         'năm hưởng nguyên lương là 12 ngày làm việc. Nếu chưa làm đủ 12 tháng thì số ngày '
                         'nghỉ phép tỷ lệ với số tháng làm việc (khoản 2 Điều 113). Về thâm niên, theo Điều '
                         '114, cứ đủ 05 năm làm việc cho một người sử dụng lao động thì số ngày nghỉ hằng '
                         'năm của người lao động được tăng thêm tương ứng 01 ngày.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 113,
                             'clause': 1,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': '12 ngày làm việc đối với người làm công việc trong điều '
                                                 'kiện bình thường;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-113'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 113,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động làm việc chưa đủ 12 tháng cho một người sử '
                                                 'dụng lao động thì số ngày nghỉ hằng năm theo tỷ lệ tương '
                                                 'ứng với số tháng làm việc.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-113'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 114,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 114. Ngày nghỉ hằng năm tăng thêm theo thâm niên làm '
                                                 'việc Cứ đủ 05 năm làm việc cho một người sử dụng lao động '
                                                 'thì số ngày nghỉ hằng năm của người lao động theo quy định '
                                                 'tại khoản 1 Điều 113 của Bộ luật này được tăng thêm tương '
                                                 'ứng 01 ngày.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-114'}],
  'keywords': ['nghỉ phép năm', '12 ngày phép', 'thâm niên 5 năm tăng 1 ngày', 'Điều 113', 'Điều 114'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art113', 'labor_45_2019_qh14_art114'],
  'expected_answer_points': ['Người làm việc đủ 12 tháng trong điều kiện bình thường được nghỉ 12 ngày làm '
                             'việc hưởng nguyên lương.',
                             'Cứ đủ 05 năm làm việc thì được tăng thêm 01 ngày nghỉ phép năm theo Điều 114.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bao phủ khoản 2 về nghỉ tỷ lệ theo tháng. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_010',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Những trường hợp nào người lao động được nghỉ việc riêng mà vẫn được hưởng nguyên lương theo '
              'quy định pháp luật lao động?',
  'ground_truth_answer': 'Theo khoản 1 Điều 115 Bộ luật Lao động 2019, người lao động được nghỉ việc riêng '
                         'mà vẫn hưởng nguyên lương và phải thông báo với người sử dụng lao động trong các '
                         'trường hợp sau: a) Kết hôn: nghỉ 03 ngày; b) Con đẻ, con nuôi kết hôn: nghỉ 01 '
                         'ngày; c) Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi; cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi của vợ '
                         'hoặc chồng; vợ hoặc chồng; con đẻ, con nuôi chết: nghỉ 03 ngày.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 115,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động được nghỉ việc riêng mà vẫn hưởng nguyên '
                                                 'lương và phải thông báo với người sử dụng lao động trong '
                                                 'trường hợp sau đây:\n'
                                                 'a) Kết hôn: nghỉ 03 ngày;\n'
                                                 'b) Con đẻ, con nuôi kết hôn: nghỉ 01 ngày;\n'
                                                 'c) Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi; cha đẻ, mẹ đẻ, cha '
                                                 'nuôi, mẹ nuôi của vợ hoặc chồng; vợ hoặc chồng; con đẻ, '
                                                 'con nuôi chết: nghỉ 03 ngày.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-115'}],
  'keywords': ['nghỉ việc riêng hưởng nguyên lương',
               'kết hôn nghỉ 3 ngày',
               'tang chế nghỉ 3 ngày',
               'Điều 115'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art115'],
  'expected_answer_points': ['Kết hôn bản thân: nghỉ 03 ngày hưởng nguyên lương.',
                             'Con đẻ, con nuôi kết hôn: nghỉ 01 ngày hưởng nguyên lương.',
                             'Tứ thân phụ mẫu, vợ/chồng, con chết: nghỉ 03 ngày hưởng nguyên lương.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu các trường hợp nghỉ việc '
                                   'riêng có hưởng nguyên lương theo Điều 115.'}},
 {'id': 'LD_011',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động trong trường hợp nào '
              'và mức khấu trừ tối đa hàng tháng là bao nhiêu?',
  'ground_truth_answer': 'Theo Điều 102 Bộ luật Lao động 2019, người sử dụng lao động chỉ được khấu trừ tiền '
                         'lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, '
                         'tài sản của người sử dụng lao động theo quy định tại Điều 129. Người lao động có '
                         'quyền được biết lý do khấu trừ tiền lương. Mức khấu trừ tiền lương hàng tháng '
                         'không được quá 30% tiền lương thực lĩnh hàng tháng của người lao động sau khi đã '
                         'trích nộp các khoản BHXH, BHYT, BHTN và thuế thu nhập cá nhân.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 102,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Người sử dụng lao động chỉ được khấu trừ tiền lương của '
                                                 'người lao động để bồi thường thiệt hại do làm hư hỏng dụng '
                                                 'cụ, thiết bị, tài sản của người sử dụng lao động theo quy '
                                                 'định tại Điều 129 của Bộ luật này.\n'
                                                 '2. Người lao động có quyền được biết lý do khấu trừ tiền '
                                                 'lương của mình.\n'
                                                 '3. Mức khấu trừ tiền lương hằng tháng không được quá 30% '
                                                 'tiền lương thực trả hằng tháng của người lao động sau khi '
                                                 'trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 127,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127'}],
  'keywords': ['khấu trừ tiền lương', 'tối đa 30%', 'Điều 102', 'Điều 129', 'bồi thường thiệt hại'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art102', 'labor_45_2019_qh14_art127'],
  'expected_answer_points': ['Chỉ được khấu trừ tiền lương để bồi thường thiệt hại tài sản theo Điều 129.',
                             'Mức khấu trừ tối đa hàng tháng không được vượt quá 30% tiền lương thực lĩnh.',
                             'Không được tùy tiện khấu trừ để phạt kỷ luật vi phạm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Ý cấm phạt lương phải có thêm khoản 2 Điều 127. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_012',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Bộ luật Lao động 2019 quy định có những hình thức xử lý kỷ luật lao động nào?',
  'ground_truth_answer': 'Theo Điều 124 Bộ luật Lao động 2019, người sử dụng lao động chỉ được áp dụng 04 '
                         'hình thức xử lý kỷ luật lao động sau đây: 1. Khiển trách; 2. Kéo dài thời hạn nâng '
                         'lương không quá 06 tháng; 3. Cách chức; 4. Sa thải. Pháp luật nghiêm cấm việc đặt '
                         'ra thêm các hình thức kỷ luật khác không được pháp luật quy định.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 124,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khiển trách.\n'
                                                 '2. Kéo dài thời hạn nâng lương không quá 06 tháng.\n'
                                                 '3. Cách chức.\n'
                                                 '4. Sa thải.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-124'}],
  'keywords': ['hình thức kỷ luật lao động',
               'Khiển trách',
               'Kéo dài thời hạn nâng lương',
               'Cách chức',
               'Sa thải',
               'Điều 124'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art124'],
  'expected_answer_points': ['Nêu đầy đủ 4 hình thức: Khiển trách, Kéo dài thời hạn nâng lương tối đa 6 '
                             'tháng, Cách chức, Sa thải.',
                             'Chỉ được áp dụng các hình thức do luật định theo Điều 124.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu 4 hình thức xử lý kỷ luật '
                                   'lao động hợp pháp.'}},
 {'id': 'LD_013',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Những hành vi nào bị nghiêm cấm đối với người sử dụng lao động khi xử lý kỷ luật lao động?',
  'ground_truth_answer': 'Theo Điều 127 Bộ luật Lao động 2019, các hành vi bị nghiêm cấm khi xử lý kỷ luật '
                         'lao động bao gồm: 1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân phẩm của '
                         'người lao động; 2. Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao '
                         'động; 3. Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không '
                         'được quy định trong nội quy lao động hoặc không thỏa thuận trong hợp đồng lao động '
                         'đã giao kết hoặc pháp luật về lao động không có quy định.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 127,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân '
                                                 'phẩm của người lao động.\n'
                                                 '2. Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.\n'
                                                 '3. Xử lý kỷ luật lao động đối với người lao động có hành '
                                                 'vi vi phạm không được quy định trong nội quy lao động hoặc '
                                                 'không thỏa thuận trong hợp đồng lao động đã giao kết hoặc '
                                                 'pháp luật về lao động không có quy định.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127'}],
  'keywords': ['hành vi bị nghiêm cấm', 'phạt tiền', 'cắt lương', 'kỷ luật lao động', 'Điều 127'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art127'],
  'expected_answer_points': ['Cấm xâm phạm sức khỏe, danh dự, nhân phẩm của người lao động.',
                             'Cấm dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật.',
                             'Cấm xử lý hành vi không có trong nội quy hoặc hợp đồng hoặc pháp luật.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu trực tiếp 3 hành vi bị cấm '
                                   'khi xử lý kỷ luật tại Điều 127.'}},
 {'id': 'LD_014',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người sử dụng lao động được áp dụng hình thức xử lý kỷ luật sa thải trong những trường hợp cụ '
              'thể nào?',
  'ground_truth_answer': 'Theo Điều 125 Bộ luật Lao động 2019, hình thức kỷ luật sa thải chỉ được áp dụng '
                         'trong các trường hợp: 1) Người lao động có hành vi trộm cắp, tham ô, đánh bạc, cố '
                         'ý gây thương tích, sử dụng ma túy tại nơi làm việc; 2) Tiết lộ bí mật kinh doanh, '
                         'bí mật công nghệ, xâm phạm quyền sở hữu trí tuệ của NSDLĐ, có hành vi gây thiệt '
                         'hại nghiêm trọng hoặc đe dọa gây thiệt hại đặc biệt nghiêm trọng về tài sản, lợi '
                         'ích của NSDLĐ hoặc quấy rối tình dục tại nơi làm việc được quy định trong nội quy '
                         'lao động; 3) Người lao động bị xử lý kỷ luật kéo dài thời hạn nâng lương hoặc cách '
                         'chức mà tái phạm trong thời gian chưa xóa kỷ luật; 4) Người lao động tự ý bỏ việc '
                         '05 ngày làm việc cộng dồn trong thời hạn 30 ngày hoặc 20 ngày làm việc cộng dồn '
                         'trong thời hạn 365 ngày tính từ ngày đầu tiên tự ý bỏ việc mà không có lý do chính '
                         'đáng.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 125,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Người lao động có hành vi trộm cắp, tham ô, đánh bạc, '
                                                 'cố ý gây thương tích, sử dụng ma túy tại nơi làm việc;\n'
                                                 '2. Người lao động có hành vi tiết lộ bí mật kinh doanh, bí '
                                                 'mật công nghệ, xâm phạm quyền sở hữu trí tuệ của người sử '
                                                 'dụng lao động, có hành vi gây thiệt hại nghiêm trọng hoặc '
                                                 'đe dọa gây thiệt hại đặc biệt nghiêm trọng về tài sản, lợi '
                                                 'ích của người sử dụng lao động hoặc quấy rối tình dục tại '
                                                 'nơi làm việc được quy định trong nội quy lao',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-125'}],
  'keywords': ['kỷ luật sa thải', 'Điều 125', 'trộm cắp', 'tự ý bỏ việc 5 ngày', 'tái phạm'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art125'],
  'expected_answer_points': ['Hành vi trộm cắp, tham ô, đánh bạc, sử dụng ma túy, cố ý gây thương tích tại '
                             'nơi làm việc.',
                             'Tiết lộ bí mật, xâm phạm sở hữu trí tuệ, quấy rối tình dục, gây thiệt hại '
                             'nghiêm trọng.',
                             'Tái phạm khi đang chấp hành kỷ luật kéo dài nâng lương hoặc cách chức.',
                             'Tự ý bỏ việc 05 ngày cộng dồn trong 30 ngày hoặc 20 ngày trong 365 ngày không '
                             'có lý do chính đáng.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung điều kiện quấy rối tình dục đã được quy định trong nội quy. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_015',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Nguyên tắc và trình tự xử lý kỷ luật lao động đối với người lao động được quy định như thế '
              'nào?',
  'ground_truth_answer': 'Theo Điều 122 Bộ luật Lao động 2019: người sử dụng lao động phải chứng minh lỗi; '
                         'bảo đảm thành phần đại diện người lao động mà người bị xử lý là thành viên, quyền '
                         'bào chữa và đại diện theo pháp luật cho người dưới 15 tuổi; việc xử lý phải ghi '
                         'thành biên bản. Khoản 2 cấm nhiều hình thức kỷ luật cho một hành vi; khoản 3 áp '
                         'dụng hình thức cao nhất cho hành vi nặng nhất khi đồng thời có nhiều hành vi. '
                         'Khoản 4 và khoản 5 quy định thời gian, tình trạng không được xử lý. Theo Điều 70 '
                         'Nghị định 145/2020/NĐ-CP: lập biên bản nếu phát hiện tại thời điểm vi phạm, nếu '
                         'phát hiện sau thì thu thập chứng cứ; thông báo họp trước ít nhất 05 ngày làm việc, '
                         'xác nhận/thỏa thuận lịch họp theo khoản 2, có thể họp khi người được mời không xác '
                         'nhận hoặc vắng mặt theo điểm c; lập biên bản cuộc họp theo khoản 3, người có thẩm '
                         'quyền ban hành và gửi quyết định trong thời hiệu theo khoản 4.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 122,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Việc xử lý kỷ luật lao động được quy định như sau:\n'
                                                 'a) Người sử dụng lao động phải chứng minh được lỗi của '
                                                 'người lao động;\n'
                                                 'b) Phải có sự tham gia của tổ chức đại diện người lao động '
                                                 'tại cơ sở mà người lao động đang bị xử lý kỷ luật là thành '
                                                 'viên;\n'
                                                 'c) Người lao động phải có mặt và có quyền tự bào chữa, nhờ '
                                                 'luật sư hoặc tổ chức đại diện người lao động bào chữa; '
                                                 'trường hợp là người chưa đủ 15 tuổi thì phải có sự tham '
                                                 'gia của người đại diện theo',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-122'},
                            {'law_id': '145/2020/NĐ-CP',
                             'article_number': 70,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khi phát hiện người lao động có hành vi vi phạm kỷ luật '
                                                 'lao động tại thời điểm xảy ra hành vi vi phạm, người sử '
                                                 'dụng lao động tiến hành lập biên bản vi phạm và thông báo '
                                                 'đến tổ chức đại diện người lao động tại cơ sở mà người lao '
                                                 'động là thành viên, người đại diện theo pháp luật của '
                                                 'người lao động chưa đủ 15 tuổi. Trường hợp người sử dụng '
                                                 'lao động phát hiện hành vi vi phạm kỷ luật lao động sau '
                                                 'thời điểm hành vi vi phạm đã xảy ra thì thực hiện',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-70'}],
  'keywords': ['trình tự kỷ luật',
               'Điều 122',
               'chứng minh lỗi',
               'đại diện người lao động',
               'biên bản kỷ luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art122',
                         'labor_145_2020_n_cp_art70_part1',
                         'labor_145_2020_n_cp_art70_part2'],
  'expected_answer_points': ['Chứng minh lỗi, thành phần có điều kiện áp dụng, quyền bào chữa và biên bản '
                             'theo Điều 122.',
                             'Khoản 2, 3 Điều 122 và các thời gian không được kỷ luật.',
                             'Phát hiện tại thời điểm vi phạm thì lập biên bản; phát hiện sau thì thu thập '
                             'chứng cứ.',
                             'Thông báo trước ít nhất 05 ngày làm việc; điều kiện họp khi thành phần vắng '
                             'mặt.',
                             'Biên bản họp, thẩm quyền và thời hiệu ban hành/gửi quyết định theo khoản 3, 4 '
                             'Điều 70.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Trả lời đủ phần trình tự; bổ sung khoản 3–4 Điều 70 và ngoại lệ họp vắng '
                                   'mặt. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_016',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần lý do nhưng phải báo '
              'trước bao nhiêu ngày?',
  'ground_truth_answer': 'Theo khoản 1 Điều 35 Bộ luật Lao động 2019, người lao động có quyền đơn phương '
                         'chấm dứt hợp đồng lao động mà không cần lý do, nhưng phải báo trước cho người sử '
                         'dụng lao động theo các thời hạn: a) Ít nhất 45 ngày nếu làm việc theo hợp đồng lao '
                         'động không xác định thời hạn; b) Ít nhất 30 ngày nếu làm việc theo hợp đồng lao '
                         'động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng; c) Ít nhất 03 ngày '
                         'làm việc nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn dưới 12 '
                         'tháng; d) Đối với một số ngành, nghề, công việc đặc thù thì thời hạn báo trước '
                         'được thực hiện theo quy định của Chính phủ.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 35,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động có quyền đơn phương chấm dứt hợp đồng lao '
                                                 'động nhưng phải báo trước cho người sử dụng lao động như '
                                                 'sau:\n'
                                                 'a) Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động '
                                                 'không xác định thời hạn;\n'
                                                 'b) Ít nhất 30 ngày nếu làm việc theo hợp đồng lao động xác '
                                                 'định thời hạn có thời hạn từ 12 tháng đến 36 tháng;\n'
                                                 'c) Ít nhất 03 ngày làm việc nếu làm việc theo hợp đồng lao '
                                                 'động xác định thời hạn có thời hạn dưới 12 tháng;\n'
                                                 'd) Đối với một số ngành, nghề,',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-35'}],
  'keywords': ['đơn phương chấm dứt hợp đồng',
               'Điều 35',
               'báo trước 45 ngày',
               'báo trước 30 ngày',
               '3 ngày làm việc'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art35'],
  'expected_answer_points': ['45 ngày với hợp đồng không xác định hạn.',
                             '30 ngày với hợp đồng 12–36 tháng.',
                             '03 ngày làm việc với hợp đồng dưới 12 tháng.',
                             'Ngành nghề/công việc đặc thù theo quy định Chính phủ tại điểm d.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Rubric phải có nhóm ngành nghề đặc thù. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_017',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Những trường hợp nào người lao động có quyền đơn phương chấm dứt hợp đồng lao động mà không '
              'cần phải báo trước?',
  'ground_truth_answer': 'Khoản 2 Điều 35 Bộ luật Lao động 2019 cho phép không báo trước khi: không được bố '
                         'trí đúng công việc, địa điểm, điều kiện đã thỏa thuận (trừ Điều 29); không được '
                         'trả đủ hoặc đúng hạn tiền lương (trừ khoản 4 Điều 97); bị ngược đãi, đánh đập, '
                         'nhục mạ, ảnh hưởng sức khỏe, nhân phẩm, danh dự hoặc cưỡng bức lao động; bị quấy '
                         'rối tình dục tại nơi làm việc; lao động nữ mang thai phải nghỉ theo khoản 1 Điều '
                         '138; đủ tuổi nghỉ hưu theo Điều 169 (trừ khi có thỏa thuận khác); hoặc người sử '
                         'dụng lao động cung cấp thông tin không trung thực theo khoản 1 Điều 16 ảnh hưởng '
                         'đến thực hiện hợp đồng.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 35,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động có quyền đơn phương chấm dứt hợp đồng lao '
                                                 'động không cần báo trước trong trường hợp sau đây:\n'
                                                 'a) Không được bố trí theo đúng công việc, địa điểm làm '
                                                 'việc hoặc không được bảo đảm điều kiện làm việc theo thỏa '
                                                 'thuận, trừ trường hợp quy định tại Điều 29 của Bộ luật '
                                                 'này;\n'
                                                 'b) Không được trả đủ lương hoặc trả lương không đúng thời '
                                                 'hạn, trừ trường hợp quy định tại khoản 4 Điều 97 của Bộ '
                                                 'luật này;\n'
                                                 'c) Bị người sử dụng lao động ngược đãi, đánh',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-35'}],
  'keywords': ['không cần báo trước', 'khoản 2 Điều 35', 'chậm trả lương', 'ngược đãi', 'quấy rối tình dục'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art35'],
  'expected_answer_points': ['Đủ bảy nhóm ở các điểm a, b, c, d, đ, e, g khoản 2 Điều 35.',
                             'Bảo lưu ngoại lệ Điều 29, khoản 4 Điều 97.',
                             'Mang thai theo khoản 1 Điều 138; tuổi hưu theo Điều 169 và ngoại lệ thỏa '
                             'thuận.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Khôi phục ngoại lệ Điều 29, khoản 4 Điều 97 và thỏa thuận tuổi hưu. '
                                   'Rubric phải bao phủ đủ bảy nhóm và các ngoại lệ. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_018',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Khi chấm dứt hợp đồng lao động, người sử dụng lao động có trách nhiệm thanh toán các khoản '
              'tiền và chốt sổ bảo hiểm xã hội trong thời hạn bao lâu?',
  'ground_truth_answer': 'Theo khoản 1 và khoản 3 Điều 48 Bộ luật Lao động 2019: Trong thời hạn 14 ngày làm '
                         'việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy '
                         'đủ các khoản tiền có liên quan đến quyền lợi của mỗi bên. Thời hạn này có thể kéo '
                         'dài nhưng không được quá 30 ngày trong một số trường hợp đặc biệt (doanh nghiệp '
                         'chấm dứt hoạt động, thay đổi cơ cấu công nghệ, thiên tai, hỏa hoạn). Ngoài ra, '
                         'người sử dụng lao động có trách nhiệm hoàn thành thủ tục xác nhận thời gian đóng '
                         'bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy tờ khác '
                         'đã giữ của người lao động (khoản 3 Điều 48). Các khoản được dẫn không ấn định '
                         'riêng một thời hạn chốt bảo hiểm bằng 14 ngày làm việc; không được suy thời hạn '
                         'thanh toán tự động áp cho mọi thủ tục bảo hiểm.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 48,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp '
                                                 'đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ '
                                                 'các khoản tiền có liên quan đến quyền lợi của mỗi bên, trừ '
                                                 'trường hợp sau đây có thể kéo dài nhưng không được quá 30 '
                                                 'ngày:\n'
                                                 'a) Người sử dụng lao động không phải là cá nhân chấm dứt '
                                                 'hoạt động;\n'
                                                 'b) Người sử dụng lao động thay đổi cơ cấu, công nghệ hoặc '
                                                 'vì lý do kinh tế;\n'
                                                 'c) Chia, tách, hợp nhất, sáp nhập; bán, cho thuê, chuyển '
                                                 'đổi loại hình',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 48,
                             'clause': 3,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã '
                                                 'hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính '
                                                 'giấy tờ khác nếu người sử dụng lao động đã giữ của người '
                                                 'lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48'}],
  'keywords': ['thanh toán khi chấm dứt hợp đồng',
               'thời hạn 14 ngày',
               'tối đa 30 ngày',
               'chốt sổ BHXH',
               'Điều 48'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art48'],
  'expected_answer_points': ['Thời hạn thanh toán đầy đủ các khoản tiền là 14 ngày làm việc (tối đa không '
                             'quá 30 ngày trong trường hợp đặc biệt).',
                             'Trách nhiệm hoàn thành thủ tục xác nhận thời gian đóng BHXH, BHTN và trả lại '
                             'sổ BHXH.',
                             'Hoàn trả toàn bộ bản chính giấy tờ của người lao động nếu có giữ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không tự gán hạn thanh toán sang thời hạn xác nhận bảo hiểm. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_019',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Điều kiện để người lao động được hưởng trợ cấp thôi việc và cách tính tiền trợ cấp thôi việc '
              'theo Bộ luật Lao động 2019 như thế nào?',
  'ground_truth_answer': 'Theo Điều 46 Bộ luật Lao động 2019, khi chấm dứt theo các khoản 1, 2, 3, 4, 6, 7, '
                         '9, 10 Điều 34, người đã làm việc thường xuyên từ đủ 12 tháng trở lên được trợ cấp '
                         'mỗi năm nửa tháng tiền lương, trừ trường hợp đủ điều kiện hưởng lương hưu theo '
                         'pháp luật bảo hiểm xã hội và trường hợp tại điểm e khoản 1 Điều 36. Thời gian tính '
                         'bằng thời gian thực tế trừ thời gian tham gia bảo hiểm thất nghiệp và thời gian đã '
                         'được trả trợ cấp thôi việc, mất việc. Tiền lương tính trợ cấp là bình quân 06 '
                         'tháng liền kề theo hợp đồng trước khi thôi việc.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 46,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khi hợp đồng lao động chấm dứt theo quy định tại các '
                                                 'khoản 1, 2, 3, 4, 6, 7, 9 và 10 Điều 34 của Bộ luật này '
                                                 'thì người sử dụng lao động có trách nhiệm trả trợ cấp thôi '
                                                 'việc cho người lao động đã làm việc thường xuyên cho mình '
                                                 'từ đủ 12 tháng trở lên, mỗi năm làm việc được trợ cấp một '
                                                 'nửa tháng tiền lương, trừ trường hợp đủ điều kiện hưởng '
                                                 'lương hưu theo quy định của pháp luật về bảo hiểm xã hội '
                                                 'và trường hợp quy định tại điểm e khoản 1 Điều 36',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-46'}],
  'keywords': ['trợ cấp thôi việc',
               'Điều 46',
               'mỗi năm nửa tháng lương',
               'trừ thời gian đóng BHTN',
               'bình quân 6 tháng'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art46'],
  'expected_answer_points': ['Đủ 12 tháng và chấm dứt trong các khoản Điều 34 được Điều 46 liệt kê.',
                             'Ngoại lệ: đủ điều kiện hưởng lương hưu hoặc điểm e khoản 1 Điều 36.',
                             'Mỗi năm nửa tháng lương; trừ thời gian BHTN và đã trả trợ cấp.',
                             'Lương bình quân 06 tháng liền kề.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không đồng nhất đủ tuổi hưu với đủ điều kiện hưởng lương hưu; bao phủ cả '
                                   'ba khoản. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_020',
  'domain': 'lao_dong',
  'question_type': 'direct',
  'question': 'Người sử dụng lao động phải gánh chịu những nghĩa vụ tài chính và trách nhiệm gì khi đơn '
              'phương chấm dứt hợp đồng lao động trái pháp luật?',
  'ground_truth_answer': 'Theo Điều 41 Bộ luật Lao động 2019, khi đơn phương chấm dứt HĐLĐ trái pháp luật, '
                         'người sử dụng lao động có các nghĩa vụ: 1) Phải nhận người lao động trở lại làm '
                         'việc theo HĐLĐ đã giao kết; 2) Phải trả tiền lương, đóng BHXH, BHYT, BHTN trong '
                         'những ngày người lao động không được làm việc và phải trả thêm cho người lao động '
                         'một khoản tiền ít nhất bằng 02 tháng tiền lương theo HĐLĐ; 3) Trường hợp vi phạm '
                         'thời hạn báo trước thì phải trả thêm một khoản tiền tương ứng với tiền lương theo '
                         'HĐLĐ trong những ngày không báo trước; 4) Nếu người lao động không muốn tiếp tục '
                         'làm việc thì ngoài các khoản trên, NSDLĐ phải trả trợ cấp thôi việc theo Điều 46; '
                         '5) Nếu NSDLĐ không muốn nhận lại và NLĐ đồng ý thì ngoài khoản 1 và trợ cấp thôi '
                         'việc theo Điều 46, hai bên thỏa thuận khoản tiền bồi thường thêm ít nhất bằng 02 '
                         'tháng tiền lương để chấm dứt HĐLĐ.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 41,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Phải nhận người lao động trở lại làm việc theo hợp đồng '
                                                 'lao động đã giao kết; phải trả tiền lương, đóng bảo hiểm '
                                                 'xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp trong những '
                                                 'ngày người lao động không được làm việc và phải trả thêm '
                                                 'cho người lao động một khoản tiền ít nhất bằng 02 tháng '
                                                 'tiền lương theo hợp đồng lao động.\n'
                                                 'Sau khi được nhận lại làm việc, người lao động hoàn trả '
                                                 'cho người sử dụng lao động các khoản tiền trợ cấp thôi '
                                                 'việc, trợ cấp mất',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-41'}],
  'keywords': ['đơn phương chấm dứt trái luật',
               'Điều 41',
               'nhận lại làm việc',
               'ít nhất 2 tháng lương',
               'tiền lương ngày không báo trước'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art41'],
  'expected_answer_points': ['Nhận lại, trả lương và đóng BHXH/BHYT/BHTN thời gian không làm; thêm ít nhất '
                             '02 tháng lương.',
                             'Vi phạm báo trước phải trả tương ứng thời gian không báo.',
                             'Người lao động không muốn lại: khoản 1 và trợ cấp Điều 46.',
                             'Người sử dụng không muốn nhận và người lao động đồng ý: thêm trợ cấp Điều 46 '
                             'và khoản thỏa thuận ít nhất 02 tháng lương.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Dẫn toàn Điều 41 thay cho quote gán sai khoản và bổ sung trợ cấp ở khoản '
                                   '3. Rubric bao phủ cả phương án không nhận lại có thỏa thuận. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_021',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Nam thử việc vị trí IT có mức lương công việc là 10 triệu đồng/tháng. Công ty chỉ trả 80% '
              'mức này và phạt trừ thêm 1 triệu đồng vì đi muộn 2 lần. Hai cách xử lý này có phù hợp Điều '
              '26, 102, 127 Bộ luật Lao động 2019 và Điều 10 Nghị định 12/2022/NĐ-CP không?',
  'ground_truth_answer': 'Cả hai cách xử lý đều không phù hợp. Điều 26 quy định lương thử việc ít nhất bằng '
                         '85% lương công việc: 10 triệu × 85% = 8,5 triệu đồng, trong khi công ty trả 8 '
                         'triệu đồng. Hành vi trả dưới 85% được nêu tại điểm c khoản 2 Điều 10 Nghị định '
                         '12/2022/NĐ-CP. Điều 102 chỉ cho khấu trừ để bồi thường thiệt hại tài sản theo Điều '
                         '129; khoản 2 Điều 127 cấm phạt tiền, cắt lương thay xử lý kỷ luật. Trừ 1 triệu vì '
                         'đi muộn là hình thức phạt tiền thuộc điều cấm này.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 26,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 26. Tiền lương thử việc Tiền lương của người lao động '
                                                 'trong thời gian thử việc do hai bên thỏa thuận nhưng ít '
                                                 'nhất phải bằng 85% mức lương của công việc đó.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 102,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động chỉ được khấu trừ tiền lương của '
                                                 'người lao động để bồi thường thiệt hại do làm hư hỏng dụng '
                                                 'cụ, thiết bị, tài sản của người sử dụng lao động theo quy '
                                                 'định tại Điều 129 của Bộ luật này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 127,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 10,
                             'clause': 2,
                             'point': 'c',
                             'annex': None,
                             'supporting_quote': 'Trả lương cho người lao động trong thời gian thử việc thấp '
                                                 'hơn 85% mức lương của công việc đó;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-10'}],
  'keywords': ['thử việc 80%', 'trừ tiền đi muộn', 'Điều 26', 'Điều 102', 'Điều 127', 'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art26',
                         'labor_45_2019_qh14_art102',
                         'labor_45_2019_qh14_art127',
                         'labor_12_2022_n_cp_art10'],
  'expected_answer_points': ['Lương công việc 10 triệu, tối thiểu thử việc 8,5 triệu; trả 8 triệu là thiếu.',
                             'Căn cứ điểm c khoản 2 Điều 10 Nghị định 12.',
                             'Phạt đi muộn bằng trừ lương không được Điều 102 cho phép và bị khoản 2 Điều '
                             '127 cấm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa sai điểm xử phạt thử việc; thu hẹp về hai hành vi được hỏi, tránh '
                                   'khung tiền phạt sai chủ thể. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_022',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Chị Lan là nhân viên kế toán, trong quá trình làm việc do sơ suất làm rơi vỡ một máy in của '
              'công ty có giá trị thiệt hại 6 triệu đồng. Lương thực lĩnh hàng tháng của chị Lan là 10 triệu '
              'đồng. Công ty quyết định khấu trừ trực tiếp 5 triệu đồng (50% lương) vào tiền lương tháng đó '
              'để bù tiền máy in. Cách khấu trừ của công ty có đúng pháp luật không?',
  'ground_truth_answer': 'Cách khấu trừ vượt giới hạn. Theo khoản 3 Điều 102 Bộ luật Lao động 2019, mức khấu '
                         'trừ hằng tháng không quá 30% tiền lương sau trích nộp các khoản bảo hiểm và thuế '
                         'thu nhập cá nhân. Với số thực lĩnh 10 triệu đồng được cho, trần là 10 triệu × 30% '
                         '= 3 triệu đồng. Khấu trừ 5 triệu vượt trần 2 triệu đồng. Đây là kết luận về giới '
                         'hạn khấu trừ mỗi tháng, không phải xác định toàn bộ khoản bồi thường.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 102,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Mức khấu trừ tiền lương hằng tháng không được quá 30% tiền '
                                                 'lương thực trả hằng tháng của người lao động sau khi trích '
                                                 'nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo '
                                                 'hiểm thất nghiệp, thuế thu nhập cá nhân.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102'}],
  'keywords': ['làm hỏng máy in', 'khấu trừ 50% lương', 'tối đa 30%', 'Điều 102', 'Điều 129'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art102'],
  'expected_answer_points': ['Trần khấu trừ 30% theo khoản 3 Điều 102.',
                             '10 triệu × 30% = 3 triệu; trừ 5 triệu vượt 2 triệu.',
                             'Không suy từ trần khấu trừ ra tổng nghĩa vụ bồi thường.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Chỉ kết luận tỷ lệ khấu trừ, không suy đoán vùng lương để tính trách '
                                   'nhiệm tổng. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_023',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Tuấn được cửa hàng tuyển làm công việc bán hàng, thu ngân phổ thông không yêu cầu trình độ '
              'chuyên môn kỹ thuật và không phải quản lý doanh nghiệp. Cửa hàng yêu cầu thử việc 90 ngày. '
              'Yêu cầu này có phù hợp Điều 25 Bộ luật Lao động 2019 không?',
  'ground_truth_answer': 'Không phù hợp. Khoản 4 Điều 25 quy định công việc khác ngoài các nhóm tại khoản 1, '
                         '2, 3 có thời gian thử việc không quá 06 ngày làm việc. Đề bài xác định đây là công '
                         'việc phổ thông không yêu cầu trình độ chuyên môn và không phải quản lý, nên 90 '
                         'ngày vượt giới hạn. Điểm b khoản 2 Điều 10 Nghị định 12/2022/NĐ-CP nêu hành vi thử '
                         'việc quá thời gian; không thể nói 90 ngày được phép cho công việc yêu cầu đại học '
                         'vì nhóm đó tối đa 60 ngày.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 25,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Không quá 180 ngày đối với công việc của người quản lý '
                                                 'doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật '
                                                 'Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh '
                                                 'doanh tại doanh nghiệp;\n'
                                                 '2. Không quá 60 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở '
                                                 'lên;\n'
                                                 '3. Không quá 30 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công '
                                                 'nhân kỹ thuật, nhân',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-25'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 10,
                             'clause': 2,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Thử việc quá thời gian quy định;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-10'}],
  'keywords': ['thử việc 3 tháng',
               'nhân viên bán hàng',
               'tối đa 30 ngày',
               '6 ngày làm việc',
               'Điều 25',
               'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art25', 'labor_12_2022_n_cp_art10'],
  'expected_answer_points': ['Căn cứ yêu cầu của công việc, không chỉ bằng cấp của Tuấn.',
                             'Nhóm công việc khác tối đa 06 ngày làm việc; 90 ngày vượt trần.',
                             'Hành vi quá thời gian tại điểm b khoản 2 Điều 10.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Mô tả yêu cầu công việc thay vì suy từ bằng cấp; sửa 90 ngày và điểm b '
                                   'khoản 2. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_024',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Bình bị sốt xuất huyết nặng phải nhập viện điều trị nội trú 6 ngày liên tiếp trong tháng '
              'và có đầy đủ giấy xác nhận ra viện của bệnh viện đa khoa. Khi trở lại làm việc, giám đốc công '
              'ty ra quyết định sa thải anh Bình với lý do anh tự ý nghỉ việc quá 05 ngày cộng dồn trong 30 '
              'ngày theo Điều 125 Bộ luật Lao động. Quyết định sa thải này có hợp pháp không?',
  'ground_truth_answer': 'Không có căn cứ sa thải vì lý do nghỉ không chính đáng trong tình huống đã cho. '
                         'Khoản 4 Điều 125 Bộ luật Lao động 2019 quy định ngưỡng tự ý bỏ việc 05 ngày cộng '
                         'dồn trong 30 ngày hoặc 20 ngày trong 365 ngày mà không có lý do chính đáng; bản '
                         'thân ốm có xác nhận của cơ sở khám chữa bệnh có thẩm quyền là lý do chính đáng. '
                         'Anh Bình có giấy xác nhận bệnh viện nên không thỏa điều kiện không có lý do chính '
                         'đáng. Không suy từ đó sang mức bồi thường chưa được hỏi.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 125,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động tự ý bỏ việc 05 ngày cộng dồn trong thời '
                                                 'hạn 30 ngày hoặc 20 ngày cộng dồn trong thời hạn 365 ngày '
                                                 'tính từ ngày đầu tiên tự ý bỏ việc mà không có lý do chính '
                                                 'đáng.\n'
                                                 'Trường hợp được coi là có lý do chính đáng bao gồm thiên '
                                                 'tai, hỏa hoạn, bản thân, thân nhân bị ốm có xác nhận của '
                                                 'cơ sở khám bệnh, chữa bệnh có thẩm quyền và trường hợp '
                                                 'khác được quy định trong nội quy lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-125'}],
  'keywords': ['sa thải vì nghỉ ốm',
               'nghỉ 5 ngày có giấy viện',
               'lý do chính đáng',
               'Điều 125',
               'sa thải trái luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art125'],
  'expected_answer_points': ['Nghỉ do bản thân ốm có giấy xác nhận thuộc lý do chính đáng.',
                             'Không đáp ứng căn cứ không có lý do chính đáng ở khoản 4 Điều 125.',
                             'Không tự xác định bồi thường theo Điều 41 cho câu hỏi này.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không áp dụng Điều 41 về đơn phương chấm dứt trực tiếp cho mọi trường '
                                   'hợp sa thải. Rubric không được giữ kết luận bồi thường Điều 41 đã bỏ '
                                   'khỏi đáp án. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_025',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Giám đốc công ty phát hiện nhân viên Cường làm mất một chiếc máy tính xách tay của công ty. '
              'Giám đốc lập tức gọi Cường vào phòng riêng, yêu cầu ký nhận biên bản kỷ luật và ký quyết định '
              'sa thải ngay trong ngày mà không mời đại diện công đoàn cơ sở và không mở phiên họp xử lý kỷ '
              'luật. Trình tự sa thải của giám đốc có đúng luật không?',
  'ground_truth_answer': 'Trình tự này không phù hợp khoản 1 Điều 122 Bộ luật Lao động 2019 và khoản 2 Điều '
                         '70 Nghị định 145/2020/NĐ-CP. Phải thông báo cuộc họp trước ít nhất 05 ngày làm '
                         'việc cho các thành phần theo điểm b, c khoản 1 Điều 122, bảo đảm quyền bào chữa và '
                         'ghi biên bản. Tổ chức đại diện tham gia là tổ chức tại cơ sở mà người bị xử lý là '
                         'thành viên; khoản 2 Điều 70 có quy định về họp khi người được mời không xác nhận '
                         'hoặc vắng mặt. Không tổ chức họp mà gọi ký ngay không đáp ứng trình tự này. Các '
                         'căn cứ được dẫn không cho phép tự kết luận quyết định đương nhiên vô hiệu.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 122,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Việc xử lý kỷ luật lao động được quy định như sau:\n'
                                                 'a) Người sử dụng lao động phải chứng minh được lỗi của '
                                                 'người lao động;\n'
                                                 'b) Phải có sự tham gia của tổ chức đại diện người lao động '
                                                 'tại cơ sở mà người lao động đang bị xử lý kỷ luật là thành '
                                                 'viên;\n'
                                                 'c) Người lao động phải có mặt và có quyền tự bào chữa, nhờ '
                                                 'luật sư hoặc tổ chức đại diện người lao động bào chữa; '
                                                 'trường hợp là người chưa đủ 15 tuổi thì phải có sự tham '
                                                 'gia của người đại diện theo pháp',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-122'},
                            {'law_id': '145/2020/NĐ-CP',
                             'article_number': 70,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hiệu xử lý kỷ luật lao động quy định tại khoản '
                                                 '1, khoản 2 Điều 123 của Bộ luật Lao động, người sử dụng '
                                                 'lao động tiến hành họp xử lý kỷ luật lao động như sau:\n'
                                                 'a) Ít nhất 05 ngày làm việc trước ngày tiến hành họp xử lý '
                                                 'kỷ luật lao động, người sử dụng lao động thông báo về nội '
                                                 'dung, thời gian, địa điểm tiến hành cuộc họp xử lý kỷ luật '
                                                 'lao động, họ tên người bị xử lý kỷ luật lao động, hành vi '
                                                 'vi phạm bị xử lý kỷ luật lao động đến các',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-70'}],
  'keywords': ['trình tự sa thải',
               'không có công đoàn',
               'Điều 122',
               'Nghị định 145/2020',
               'sa thải trái luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art122',
                         'labor_145_2020_n_cp_art70_part1',
                         'labor_145_2020_n_cp_art70_part2'],
  'expected_answer_points': ['Thông báo trước 05 ngày làm việc và họp theo khoản 2 Điều 70.',
                             'Quyền bào chữa và đại diện có điều kiện theo khoản 1 Điều 122.',
                             'Không họp là không đúng trình tự; không tự gán hệ quả vô hiệu.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ vô hiệu; phân biệt đại diện người lao động là thành viên và điều kiện '
                                   'họp vắng mặt. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_026',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Công ty phần mềm X khi tuyển dụng kỹ sư lập trình Dũng yêu cầu Dũng phải nộp bản chính bằng '
              'tốt nghiệp đại học gốc và đóng 20 triệu đồng tiền ký quỹ bảo đảm không nhảy việc trong 2 năm. '
              'Công ty cam kết sẽ trả lại tiền và bằng sau khi hết hợp đồng. Yêu cầu của công ty X có được '
              'pháp luật cho phép không?',
  'ground_truth_answer': 'Không được phép. Khoản 1, 2 Điều 17 Bộ luật Lao động 2019 cấm giữ bản chính văn '
                         'bằng và yêu cầu bảo đảm bằng tiền/tài sản cho việc thực hiện hợp đồng. Điểm a, b '
                         'khoản 2 Điều 9 Nghị định 12/2022/NĐ-CP quy định các hành vi tương ứng; điểm d, đ '
                         'khoản 3 buộc trả lại bản chính và tiền/tài sản đã giữ, kèm tiền lãi đối với tiền '
                         'đã giữ theo quy định ở điểm đ. Cam kết trả lại sau 2 năm không loại bỏ điều cấm.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 17,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của '
                                                 'người lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 17,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Yêu cầu người lao động phải thực hiện biện pháp bảo đảm '
                                                 'bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng '
                                                 'lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 2,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Giữ bản chính giấy tờ tùy thân, văn bằng hoặc chứng chỉ '
                                                 'của người lao động khi giao kết hoặc thực hiện hợp đồng '
                                                 'lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 2,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Buộc người lao động thực hiện biện pháp bảo đảm bằng tiền '
                                                 'hoặc tài sản khác cho việc thực hiện hợp đồng lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 3,
                             'point': 'd',
                             'annex': None,
                             'supporting_quote': 'Buộc người sử dụng lao động trả lại bản chính giấy tờ tùy '
                                                 'thân; văn bằng; chứng chỉ đã giữ của người lao động đối '
                                                 'với hành vi vi phạm quy định tại điểm a khoản 2 Điều này;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 9,
                             'clause': 3,
                             'point': 'đ',
                             'annex': None,
                             'supporting_quote': 'Buộc người sử dụng lao động trả lại số tiền hoặc tài sản '
                                                 'đã giữ của người lao động cộng với khoản tiền lãi của số '
                                                 'tiền đã giữ của người lao động tính theo mức lãi suất tiền '
                                                 'gửi không kỳ hạn cao nhất của các ngân hàng thương mại nhà '
                                                 'nước công bố tại thời điểm xử phạt đối với hành vi vi phạm '
                                                 'quy định tại điểm b khoản 2 Điều này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-9'}],
  'keywords': ['giữ bằng đại học gốc',
               'đặt cọc tiền ký quỹ',
               'hành vi bị cấm',
               'Điều 17',
               'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art17',
                         'labor_12_2022_n_cp_art9_part1',
                         'labor_12_2022_n_cp_art9_part2'],
  'expected_answer_points': ['Giữ bằng và thu ký quỹ đều bị Điều 17 cấm.',
                             'Hai hành vi tại điểm a, b khoản 2 Điều 9.',
                             'Hoàn trả bản chính và tiền/tài sản, tiền lãi theo khoản 3 Điều 9.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Loại mức phạt công ty áp nhầm khung cá nhân; thêm nguồn biện pháp hoàn '
                                   'trả. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_027',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Giang ký hợp đồng lao động xác định thời hạn 2 năm với công ty may mặc; công việc không '
              'thuộc nhóm đặc thù có thời hạn báo trước riêng. Khi hợp đồng mới thực hiện được 6 tháng, công '
              "ty gửi thông báo cho anh Giang nghỉ việc sau 15 ngày với lý do 'năng suất làm việc chưa đạt "
              "kỳ vọng của ban giám đốc', trong khi công ty chưa từng ban hành quy chế đánh giá mức độ hoàn "
              'thành công việc. Công ty chấm dứt HĐLĐ như vậy có hợp pháp không?',
  'ground_truth_answer': 'Hành vi của công ty là đơn phương chấm dứt hợp đồng lao động trái pháp luật vì vi '
                         'phạm cả về lý do lẫn thời hạn báo trước. Thứ nhất, theo điểm a khoản 1 Điều 36 Bộ '
                         'luật Lao động 2019, người sử dụng lao động chỉ được đơn phương chấm dứt khi NLĐ '
                         'thường xuyên không hoàn thành công việc theo tiêu chí đánh giá trong quy chế do '
                         'NSDLĐ ban hành sau khi tham khảo ý kiến tổ chức đại diện người lao động; việc công '
                         "ty chưa có quy chế đánh giá nhưng lấy cớ 'chưa đạt kỳ vọng' là không có căn cứ "
                         'pháp lý. Thứ hai, đối với hợp đồng lao động xác định thời hạn từ 12 đến 36 tháng, '
                         'công ty phải báo trước ít nhất 30 ngày theo điểm b khoản 2 Điều 36; việc chỉ báo '
                         'trước 15 ngày là vi phạm thời hạn báo trước. Do đó, công ty đã đơn phương chấm dứt '
                         'HĐLĐ trái pháp luật và phải gánh chịu các nghĩa vụ bồi thường theo Điều 41 BLLĐ.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 36,
                             'clause': 1,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Người lao động thường xuyên không hoàn thành công việc '
                                                 'theo hợp đồng lao động được xác định theo tiêu chí đánh '
                                                 'giá mức độ hoàn thành công việc trong quy chế của người sử '
                                                 'dụng lao động. Quy chế đánh giá mức độ hoàn thành công '
                                                 'việc do người sử dụng lao động ban hành nhưng phải tham '
                                                 'khảo ý kiến tổ chức đại diện người lao động tại cơ sở đối '
                                                 'với nơi có tổ chức đại diện người lao động tại cơ sở;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-36'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 36,
                             'clause': 2,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Ít nhất 30 ngày đối với hợp đồng lao động xác định thời '
                                                 'hạn có thời hạn từ 12 tháng đến 36 tháng;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-36'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 41,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phải nhận người lao động trở lại làm việc theo hợp đồng '
                                                 'lao động đã giao kết; phải trả tiền lương, đóng bảo hiểm '
                                                 'xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp trong những '
                                                 'ngày người lao động không được làm việc và phải trả thêm '
                                                 'cho người lao động một khoản tiền ít nhất bằng 02 tháng '
                                                 'tiền lương theo hợp đồng lao động.\n'
                                                 'Sau khi được nhận lại làm việc, người lao động hoàn trả '
                                                 'cho người sử dụng lao động các khoản tiền trợ cấp thôi '
                                                 'việc, trợ cấp mất',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-41'}],
  'keywords': ['đơn phương chấm dứt trái luật',
               'chưa có quy chế đánh giá',
               'báo trước 15 ngày',
               'Điều 36',
               'Điều 41'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art36', 'labor_45_2019_qh14_art41'],
  'expected_answer_points': ['Khẳng định công ty chấm dứt HĐLĐ trái pháp luật.',
                             'Lý do không hợp pháp vì thiếu quy chế đánh giá mức độ hoàn thành công việc '
                             'theo điểm a khoản 1 Điều 36.',
                             'Vi phạm thời hạn báo trước: HĐLĐ 2 năm phải báo trước ít nhất 30 ngày, báo '
                             'trước 15 ngày là sai luật.',
                             'Công ty phải bồi thường theo Điều 41 BLLĐ 2019.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Đủ giả định công việc không đặc thù để chốt hạn báo trước 30 ngày. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_028',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Chị Hoa đang mang thai tháng thứ 5, làm việc theo hợp đồng lao động xác định thời hạn 1 năm. '
              'Giám đốc công ty ra quyết định đơn phương chấm dứt hợp đồng lao động với chị Hoa với lý do '
              'công ty đang gặp khó khăn và thu hẹp quy mô sản xuất. Quyết định của giám đốc có đúng luật '
              'không?',
  'ground_truth_answer': 'Quyết định đơn phương chấm dứt trong tình huống này không phù hợp khoản 3 Điều 37 '
                         'Bộ luật Lao động 2019: người sử dụng lao động không được thực hiện quyền đơn '
                         'phương chấm dứt đối với lao động nữ mang thai. Đề bài mô tả công ty vẫn hoạt động '
                         'và đơn phương chấm dứt vì khó khăn, không phải trường hợp tổ chức chấm dứt hoạt '
                         'động. Kết luận này giới hạn vào quyền đơn phương chấm dứt được hỏi.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 37,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động nữ mang thai; người lao động đang nghỉ thai '
                                                 'sản hoặc nuôi con dưới 12 tháng tuổi.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-37'}],
  'keywords': ['chấm dứt HĐLĐ lao động nữ mang thai',
               'mang thai tháng thứ 5',
               'Điều 37',
               'Điều 137',
               'Điều 41'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art37'],
  'expected_answer_points': ['Chị Hoa đang mang thai.',
                             'Khoản 3 Điều 37 cấm thực hiện quyền đơn phương chấm dứt trong trường hợp này.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Thu hẹp kết luận theo Điều 37, không thêm chế tài không trích dẫn. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_029',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Hùng chấm dứt HĐLĐ hợp pháp ngày 01/10/2024 sau khi đã báo trước đủ hạn và bàn giao. Đến '
              'ngày 15/11/2024 công ty vẫn chưa trả lương cuối và chưa hoàn thành xác nhận, trả lại giấy tờ '
              'bảo hiểm, với lý do chưa tuyển người thay. Đối chiếu Điều 48 Bộ luật Lao động 2019, công ty '
              'có đáp ứng nghĩa vụ không và anh Hùng có thể yêu cầu thực hiện những nghĩa vụ nào?',
  'ground_truth_answer': 'Không đáp ứng nghĩa vụ theo Điều 48. Khoản 1 quy định thanh toán trong 14 ngày làm '
                         'việc kể từ chấm dứt, một số trường hợp được kéo dài nhưng không quá 30 ngày. '
                         'Khoảng từ 01/10 đến 15/11 đã vượt cả giới hạn kéo dài; chưa tuyển người thay không '
                         'nằm trong các trường hợp được nêu. Theo điểm a khoản 3, người sử dụng lao động '
                         'phải hoàn thành xác nhận thời gian đóng BHXH, BHTN và trả lại cùng bản chính giấy '
                         'tờ đã giữ. Anh Hùng có thể yêu cầu thanh toán các khoản còn thiếu và thực hiện '
                         'việc xác nhận, hoàn trả giấy tờ này; nguồn được dẫn không xác định một thời hạn '
                         'riêng 14 ngày cho việc chốt bảo hiểm.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 48,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp '
                                                 'đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ '
                                                 'các khoản tiền có liên quan đến quyền lợi của mỗi bên, trừ '
                                                 'trường hợp sau đây có thể kéo dài nhưng không được quá 30 '
                                                 'ngày:\n'
                                                 'a) Người sử dụng lao động không phải là cá nhân chấm dứt '
                                                 'hoạt động;\n'
                                                 'b) Người sử dụng lao động thay đổi cơ cấu, công nghệ hoặc '
                                                 'vì lý do kinh tế;\n'
                                                 'c) Chia, tách, hợp nhất, sáp nhập; bán, cho thuê, chuyển '
                                                 'đổi loại hình',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 48,
                             'clause': 3,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã '
                                                 'hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính '
                                                 'giấy tờ khác nếu người sử dụng lao động đã giữ của người '
                                                 'lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48'}],
  'keywords': ['chậm trả lương sau nghỉ việc',
               'giữ sổ BHXH',
               'quá 14 ngày làm việc',
               'Điều 48',
               'khiếu nại lao động'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art48'],
  'expected_answer_points': ['Thanh toán 14 ngày làm việc, trường hợp kéo dài không quá 30 ngày.',
                             'Thời gian đã vượt giới hạn, thiếu người thay không phải căn cứ trì hoãn.',
                             'Yêu cầu xác nhận thời gian BHXH/BHTN và hoàn trả giấy tờ; không gán hạn 14 '
                             'ngày riêng cho chốt BHXH.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ hướng dẫn cơ quan/lãi tố tụng ngoài căn cứ; làm rõ ngày nghỉ và giới '
                                   'hạn 14/30 ngày. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_030',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Trong tháng 10/2024, công ty may áp dụng 8 giờ làm việc bình thường/ngày, ép công nhân làm '
              'thêm 4 giờ/ngày trong 15 ngày (60 giờ làm thêm/tháng), không có sự đồng ý. Chỉ xét điều kiện '
              'và giới hạn tại Điều 107 Bộ luật Lao động 2019, việc tổ chức này có vi phạm không?',
  'ground_truth_answer': 'Có hai điểm không phù hợp khoản 2 Điều 107: không có sự đồng ý của người lao động '
                         'và 60 giờ làm thêm trong tháng vượt giới hạn 40 giờ. Làm thêm 4 giờ so với 8 giờ '
                         'bình thường đạt 50%; tổng 12 giờ/ngày tự nó không chứng minh vượt trần ngày. Không '
                         'thể suy ra mức phạt từ dải 41–60 giờ: Điều 18 Nghị định 12/2022/NĐ-CP phân dải mức '
                         'phạt tại khoản 4 theo số người lao động vi phạm, không theo số giờ.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 107,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động được sử dụng người lao động làm '
                                                 'thêm giờ khi đáp ứng đầy đủ các yêu cầu sau đây:\n'
                                                 'a) Phải được sự đồng ý của người lao động;\n'
                                                 'b) Bảo đảm số giờ làm thêm của người lao động không quá '
                                                 '50% số giờ làm việc bình thường trong 01 ngày; trường hợp '
                                                 'áp dụng quy định thời giờ làm việc bình thường theo tuần '
                                                 'thì tổng số giờ làm việc bình thường và số giờ làm thêm '
                                                 'không quá 12 giờ trong 01 ngày; không quá 40 giờ trong 01 '
                                                 'tháng;\n'
                                                 'c) Bảo đảm',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-107'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 18,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phạt tiền đối với người sử dụng lao động khi có một trong '
                                                 'các hành vi: không đảm bảo cho người lao động nghỉ trong '
                                                 'giờ làm việc hoặc nghỉ chuyển ca theo quy định của pháp '
                                                 'luật; huy động người lao động làm thêm giờ vượt quá số giờ '
                                                 'theo quy định của pháp luật theo một trong các mức sau '
                                                 'đây:\n'
                                                 'a) Từ 5.000.000 đồng đến 10.000.000 đồng đối với vi phạm '
                                                 'từ 01 người đến 10 người lao động;\n'
                                                 'b) Từ 10.000.000 đồng đến 20.000.000 đồng đối với vi phạm '
                                                 'từ 11',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-18'}],
  'keywords': ['tăng ca 60 giờ một tháng',
               'quá 40 giờ một tháng',
               'ép buộc làm thêm giờ',
               'Điều 107',
               'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art107', 'labor_12_2022_n_cp_art18'],
  'expected_answer_points': ['Thiếu sự đồng ý.',
                             '60 giờ/tháng vượt 40 giờ.',
                             '4/8 giờ bằng 50%, không vượt trần ngày trong dữ kiện này.',
                             'Không tính phạt theo dải số giờ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   '60 giờ không phải dải giờ dùng định mức phạt; đạt trần ngày không phải '
                                   'vi phạm thứ ba. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_031',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Khoa làm việc theo hợp đồng lao động không xác định thời hạn tại một công ty thương mại, '
              'công việc không thuộc ngành nghề đặc thù có thời hạn báo trước riêng. Do tìm được công việc '
              'mới, anh Khoa gửi đơn xin chấm dứt hợp đồng lao động và thông báo sẽ làm việc nốt 45 ngày. '
              'Giám đốc công ty từ chối nhận đơn với lý do phòng ban đang thiếu người và dọa nếu anh Khoa '
              'nghỉ sẽ không trả lương tháng cuối. Anh Khoa có được quyền nghỉ việc không?',
  'ground_truth_answer': 'Theo điểm a khoản 1 Điều 35 Bộ luật Lao động 2019, với HĐLĐ không xác định thời '
                         'hạn và công việc không đặc thù như đề bài, anh Khoa có quyền đơn phương chấm dứt '
                         'khi báo trước ít nhất 45 ngày, không phụ thuộc sự đồng ý của giám đốc. Cần có '
                         'thông báo hợp lệ cho người sử dụng lao động. Theo khoản 1 Điều 48, phải thanh toán '
                         'đầy đủ các khoản trong 14 ngày làm việc, trừ các trường hợp được kéo dài không quá '
                         '30 ngày; khoản 3 quy định nghĩa vụ xác nhận thời gian bảo hiểm và trả lại giấy tờ. '
                         'Không có căn cứ giữ lương chỉ vì người lao động thực hiện quyền nghỉ việc.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 35,
                             'clause': 1,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động không '
                                                 'xác định thời hạn;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-35'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 48,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp '
                                                 'đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ '
                                                 'các khoản tiền có liên quan đến quyền lợi của mỗi bên, trừ '
                                                 'trường hợp sau đây có thể kéo dài nhưng không được quá 30 '
                                                 'ngày:\n'
                                                 'a) Người sử dụng lao động không phải là cá nhân chấm dứt '
                                                 'hoạt động;\n'
                                                 'b) Người sử dụng lao động thay đổi cơ cấu, công nghệ hoặc '
                                                 'vì lý do kinh tế;\n'
                                                 'c) Chia, tách, hợp nhất, sáp nhập; bán, cho thuê, chuyển '
                                                 'đổi loại',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48'}],
  'keywords': ['HĐLĐ không xác định thời hạn',
               'báo trước 45 ngày',
               'quyền đơn phương chấm dứt',
               'Điều 35',
               'Điều 48'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art35', 'labor_45_2019_qh14_art48'],
  'expected_answer_points': ['Báo trước ít nhất 45 ngày, thông báo hợp lệ; không cần giám đốc chấp thuận.',
                             'Công việc không thuộc nhóm đặc thù.',
                             'Thanh toán theo khoản 1 Điều 48 và nghĩa vụ bảo hiểm theo khoản 3, không giữ '
                             'lương để cản nghỉ việc.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Giới hạn công việc không đặc thù; tách thời hạn thanh toán và nghĩa vụ '
                                   'bảo hiểm. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_032',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Công ty TNHH M chậm trả lương 2 tháng liên tiếp cho kỹ sư Long mà không có lý do chính đáng '
              'và không thông báo trước. Anh Long quyết định nộp đơn nghỉ việc ngay trong ngày và không làm '
              'việc tiếp. Công ty cho rằng anh Long đơn phương chấm dứt HĐLĐ trái pháp luật vì không báo '
              'trước 30 ngày và kiện đòi bồi thường nửa tháng tiền lương. Lập luận của công ty có đúng '
              'không?',
  'ground_truth_answer': 'Lập luận phải báo trước 30 ngày là không phù hợp điểm b khoản 2 Điều 35 Bộ luật '
                         'Lao động 2019: người lao động được đơn phương chấm dứt không báo trước khi không '
                         'được trả đủ hoặc đúng hạn lương, trừ trường hợp tại khoản 4 Điều 97. Dữ kiện công '
                         'ty chậm hai tháng không có lý do chính đáng không cho thấy ngoại lệ đó. Không thể '
                         'chỉ dựa vào việc không báo trước để coi anh Long đơn phương chấm dứt trái pháp '
                         'luật.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 35,
                             'clause': 2,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Không được trả đủ lương hoặc trả lương không đúng thời '
                                                 'hạn, trừ trường hợp quy định tại khoản 4 Điều 97 của Bộ '
                                                 'luật này;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-35'}],
  'keywords': ['nợ lương 2 tháng',
               'nghỉ việc không báo trước',
               'khoản 2 Điều 35',
               'chậm trả lương',
               'chấm dứt hợp pháp'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art35'],
  'expected_answer_points': ['Quyền không báo trước tại điểm b khoản 2 Điều 35.',
                             'Nêu ngoại lệ khoản 4 Điều 97 và dữ kiện không thể hiện ngoại lệ.',
                             'Không coi nghỉ trái pháp luật chỉ vì không báo trước.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ các khoản lãi/trợ cấp chưa có nguồn, chỉ trả lời quyền không báo '
                                   'trước. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_033',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Chị Mai ký hợp đồng lao động làm nhân viên văn phòng. Do xưởng sản xuất thiếu nhân lực bốc '
              'xếp, giám đốc ra quyết định điều chuyển chị Mai xuống kho bốc hàng hóa nặng trong thời hạn 90 '
              'ngày làm việc trong năm. Chị Mai không đồng ý nhưng giám đốc nói NSDLĐ có quyền điều chuyển '
              'trong nội bộ doanh nghiệp. Quyết định điều chuyển của giám đốc có đúng luật không?',
  'ground_truth_answer': 'Quyết định điều chuyển của giám đốc là trái pháp luật. Theo khoản 1 Điều 29 Bộ '
                         'luật Lao động 2019, khi gặp khó khăn đột xuất do thiên tai, dịch bệnh, hoặc do nhu '
                         'cầu sản xuất kinh doanh thì người sử dụng lao động được quyền tạm thời chuyển '
                         'người lao động làm công việc khác so với HĐLĐ nhưng không được quá 60 ngày làm '
                         'việc cộng dồn trong 01 năm; trường hợp chuyển quá 60 ngày làm việc cộng dồn trong '
                         '01 năm thì chỉ được thực hiện khi người lao động đồng ý bằng văn bản. Việc giám '
                         'đốc tự ý điều chuyển 90 ngày làm việc mà không có sự đồng ý của chị Mai là vi phạm '
                         'giới hạn thời gian điều chuyển. Ngoài ra, NSDLĐ phải báo trước cho NLĐ ít nhất 03 '
                         'ngày làm việc và công việc mới phải phù hợp với sức khỏe, giới tính của NLĐ (khoản '
                         '2 Điều 29).',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 29,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Khi gặp khó khăn đột xuất do thiên tai, hỏa hoạn, dịch '
                                                 'bệnh nguy hiểm, áp dụng biện pháp ngăn ngừa, khắc phục tai '
                                                 'nạn lao động, bệnh nghề nghiệp, sự cố điện, nước hoặc do '
                                                 'nhu cầu sản xuất, kinh doanh thì người sử dụng lao động '
                                                 'được quyền tạm thời chuyển người lao động làm công việc '
                                                 'khác so với hợp đồng lao động nhưng không được quá 60 ngày '
                                                 'làm việc cộng dồn trong 01 năm; trường hợp chuyển người '
                                                 'lao động làm công việc khác so với hợp đồng lao',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-29'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 29,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Khi tạm thời chuyển người lao động làm công việc khác so '
                                                 'với hợp đồng lao động quy định tại khoản 1 Điều này, người '
                                                 'sử dụng lao động phải báo cho người lao động biết trước ít '
                                                 'nhất 03 ngày làm việc, thông báo rõ thời hạn làm tạm thời '
                                                 'và bố trí công việc phù hợp với sức khỏe, giới tính của '
                                                 'người lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-29'}],
  'keywords': ['chuyển làm công việc khác',
               'tối đa 60 ngày',
               'quá 60 ngày cần đồng ý',
               'Điều 28',
               'điều chuyển trái luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art29'],
  'expected_answer_points': ['Khẳng định quyết định điều chuyển 90 ngày của giám đốc là trái pháp luật.',
                             'Căn cứ khoản 1 Điều 29 BLLĐ: chuyển việc khác không được quá 60 ngày làm việc '
                             'cộng dồn trong 1 năm.',
                             'Nếu chuyển quá 60 ngày bắt buộc phải có sự đồng ý bằng văn bản của người lao '
                             'động.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa Điều 28 thành Điều 29; đúng điều kiện thời gian và văn bản. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_034',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Tháng 08/2024, Công ty K tuyển nhân viên làm việc trực tiếp tại quận Cầu Giấy, Hà Nội; đề bài '
              'xác định nơi hoạt động này thuộc Vùng I theo Nghị định 74/2024/NĐ-CP. Người lao động hưởng '
              'lương tháng, làm đủ thời giờ bình thường và hoàn thành công việc thỏa thuận. Lương công việc '
              'là 4.500.000 đồng/tháng; lương thử việc theo hợp đồng thử việc riêng là 3.825.000 đồng/tháng. '
              'Hãy đối chiếu mức lương công việc với tối thiểu vùng và tỷ lệ lương thử việc với Điều 26 Bộ '
              'luật Lao động 2019.',
  'ground_truth_answer': 'Khoản 1 Điều 3 và khoản 1 Điều 4 Nghị định 74/2024/NĐ-CP quy định Vùng I là '
                         '4.960.000 đồng/tháng cho người hưởng lương tháng làm đủ giờ bình thường và hoàn '
                         'thành công việc. Mức 4.500.000 thấp hơn 460.000 đồng, nên không đáp ứng mức tối '
                         'thiểu của lương công việc trong tháng 08/2024. Riêng tỷ lệ thử việc: 3.825.000 / '
                         '4.500.000 = 85%, đạt tỷ lệ tối thiểu tại Điều 26. Không được từ việc lương công '
                         'việc thấp hơn mức tối thiểu suy ngay rằng tỷ lệ thử việc cũng dưới 85%; cần điều '
                         'chỉnh lương công việc phù hợp và xác định lương thử việc trên mức lương công việc '
                         'phù hợp.',
  'ground_truth_articles': [{'law_id': '74/2024/NĐ-CP',
                             'article_number': 3,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Quy định mức lương tối thiểu tháng và mức lương tối thiểu '
                                                 'giờ đối với người lao động làm việc cho người sử dụng lao '
                                                 'động theo vùng như sau:\n'
                                                 'Vùng\n'
                                                 'Mức lương tối thiểu tháng (Đơn vị: đồng/tháng)\n'
                                                 'Mức lương tối thiểu giờ (Đơn vị: đồng/giờ) Vùng I '
                                                 '4.960.000 23.800 Vùng II 4.410.000 21.200 Vùng III '
                                                 '3.860.000 18.600 Vùng IV 3.450.000 16.600',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_74_2024_ND_CP::ART-3'},
                            {'law_id': '74/2024/NĐ-CP',
                             'article_number': 4,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Mức lương tối thiểu tháng là mức lương thấp nhất làm cơ sở '
                                                 'để thỏa thuận và trả lương đối với người lao động áp dụng '
                                                 'hình thức trả lương theo tháng, bảo đảm mức lương theo '
                                                 'công việc hoặc chức danh của người lao động làm việc đủ '
                                                 'thời giờ làm việc bình thường trong tháng và hoàn thành '
                                                 'định mức lao động hoặc công việc đã thỏa thuận không được '
                                                 'thấp hơn mức lương tối thiểu tháng.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_74_2024_ND_CP::ART-4'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 26,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 26. Tiền lương thử việc Tiền lương của người lao động '
                                                 'trong thời gian thử việc do hai bên thỏa thuận nhưng ít '
                                                 'nhất phải bằng 85% mức lương của công việc đó.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26'}],
  'keywords': ['lương thấp hơn tối thiểu vùng',
               'Vùng I 4.960.000',
               'Nghị định 74/2024',
               'Điều 4',
               'Cầu Giấy Hà Nội'],
  'relevant_chunk_ids': ['labor_74_2024_n_cp_art3', 'labor_74_2024_n_cp_art4', 'labor_45_2019_qh14_art26'],
  'expected_answer_points': ['Nơi làm việc thực tế Vùng I, tháng 08/2024, lương tháng, đủ giờ và công việc.',
                             '4.500.000 < 4.960.000; thiếu 460.000 đồng.',
                             '3.825.000 / 4.500.000 = 85%, phân biệt kiểm tra tỷ lệ với tính hợp pháp của '
                             'lương công việc.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung nơi làm việc thực tế, đủ giờ/định mức; không suy từ lương chính '
                                   'thức sai ra thử việc sai. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_035',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Công ty yêu cầu anh Quang đi làm vào ngày Quốc khánh 02/09 trong ca ban ngày 8 tiếng, anh '
              'Quang hưởng lương ngày và không làm ban đêm. Cuối tháng, công ty chỉ trả cho anh Quang 100% '
              'tiền lương của ngày làm việc đó giống như ngày thường. Công ty tính lương như vậy có đúng '
              'không và anh Quang phải được trả tổng cộng bao nhiêu phần trăm lương cho ngày làm việc này?',
  'ground_truth_answer': 'Công ty tính lương như vậy là hoàn toàn sai. Theo khoản 1 Điều 112 Bộ luật Lao '
                         'động 2019, ngày Quốc khánh 02/09 là ngày nghỉ lễ hưởng nguyên lương (người lao '
                         'động được hưởng 100% lương dù không đi làm). Khi người lao động đi làm vào ngày '
                         'nghỉ lễ, theo điểm c khoản 1 Điều 98, người lao động được trả tiền lương làm thêm '
                         'giờ ít nhất bằng 300% đơn giá tiền lương hoặc tiền lương thực trả của công việc '
                         'đang làm, chưa kể tiền lương ngày nghỉ lễ hưởng nguyên lương đối với người hưởng '
                         'lương ngày. Như vậy, tổng cộng anh Quang phải nhận được ít nhất 400% tiền lương '
                         'cho ngày làm việc này (100% lương ngày lễ theo Điều 112 + ít nhất 300% tiền lương '
                         'làm thêm giờ ngày lễ theo Điều 98).',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 98,
                             'clause': 1,
                             'point': 'c',
                             'annex': None,
                             'supporting_quote': 'Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít nhất '
                                                 'bằng 300% chưa kể tiền lương ngày lễ, tết, ngày nghỉ có '
                                                 'hưởng lương đối với người lao động hưởng lương ngày.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-98'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 112,
                             'clause': 1,
                             'point': 'đ',
                             'annex': None,
                             'supporting_quote': 'Quốc khánh: 02 ngày (ngày 02 tháng 9 dương lịch và 01 ngày '
                                                 'liền kề trước hoặc sau);',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-112'}],
  'keywords': ['lương ngày lễ 2/9',
               'làm thêm ngày lễ',
               '300% lương',
               'hưởng nguyên lương 100%',
               'tổng cộng 400%',
               'Điều 98',
               'Điều 112'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art98', 'labor_45_2019_qh14_art112'],
  'expected_answer_points': ['Khẳng định công ty tính lương như ngày thường là trái pháp luật.',
                             'Căn cứ Điều 112: ngày nghỉ lễ hưởng nguyên lương 100%.',
                             'Căn cứ điểm c khoản 1 Điều 98: làm thêm ngày lễ hưởng thêm ít nhất 300% chưa '
                             'kể lương ngày lễ (tổng nhận ít nhất 400%).'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Nêu rõ hưởng lương ngày và làm ban ngày để phép tính 400% đủ dữ kiện. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_036',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Tân là công nhân may, trong ca làm việc sơ suất may sai mẫu 10 chiếc áo. Sau phiên họp kỷ '
              'luật, công ty ban hành một quyết định xử lý kỷ luật áp dụng đồng thời hai hình thức: Khiển '
              'trách bằng văn bản và Kéo dài thời hạn nâng lương 6 tháng đối với anh Tân. Quyết định kỷ luật '
              'của công ty có đúng quy định pháp luật không?',
  'ground_truth_answer': 'Quyết định xử lý kỷ luật của công ty là vi phạm pháp luật. Theo khoản 2 Điều 122 '
                         "Bộ luật Lao động 2019 quy định về nguyên tắc xử lý kỷ luật lao động: 'Không được "
                         'áp dụng nhiều hình thức xử lý kỷ luật lao động đối với một hành vi vi phạm kỷ luật '
                         "lao động'. Do anh Tân chỉ có một hành vi vi phạm (may sai mẫu áo), công ty chỉ "
                         'được lựa chọn áp dụng một trong các hình thức kỷ luật quy định tại Điều 124 (hoặc '
                         'là Khiển trách, hoặc là Kéo dài thời hạn nâng lương không quá 06 tháng). Việc công '
                         'ty áp dụng cùng lúc cả hai hình thức kỷ luật đối với một hành vi vi phạm duy nhất '
                         'là vi phạm nguyên tắc xử lý kỷ luật của Bộ luật Lao động 2019.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 122,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Không được áp dụng nhiều hình thức xử lý kỷ luật lao động '
                                                 'đối với một hành vi vi phạm kỷ luật lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-122'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 124,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khiển trách.\n'
                                                 '2. Kéo dài thời hạn nâng lương không quá 06 tháng.\n'
                                                 '3. Cách chức.\n'
                                                 '4. Sa thải.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-124'}],
  'keywords': ['áp dụng nhiều hình thức kỷ luật',
               'khoản 3 Điều 122',
               'khiển trách và kéo dài nâng lương',
               'Điều 124',
               'kỷ luật trái luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art122', 'labor_45_2019_qh14_art124'],
  'expected_answer_points': ['Một hành vi không được áp dụng đồng thời khiển trách và kéo dài nâng lương.',
                             'Căn cứ khoản 2 Điều 122, các hình thức tại Điều 124.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điều cấm nhiều hình thức cho một hành vi nằm khoản 2, không phải khoản '
                                   '3. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_037',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Chị Yến hoàn thành thời gian thử việc 2 tháng cho vị trí nhân viên hành chính văn phòng. Kết '
              'thúc 2 tháng, công ty đánh giá chị Yến làm việc ổn định nhưng muốn theo dõi thêm kỹ năng nên '
              'yêu cầu chị ký tiếp một hợp đồng thử việc lần hai thêm 2 tháng nữa cho cùng vị trí đó. Yêu '
              'cầu ký tiếp hợp đồng thử việc lần 2 của công ty có đúng pháp luật không?',
  'ground_truth_answer': 'Không phù hợp Điều 25 Bộ luật Lao động 2019: chỉ được thử việc một lần đối với một '
                         'công việc. Theo khoản 1 Điều 27, khi hết thời gian phải thông báo kết quả; nếu đạt '
                         'thì tiếp tục HĐLĐ đã ký hoặc giao kết HĐLĐ nếu trước đó ký hợp đồng thử việc '
                         'riêng; nếu không đạt thì chấm dứt hợp đồng tương ứng. Thử việc quá một lần cho '
                         'cùng công việc là hành vi tại điểm a khoản 2 Điều 10 Nghị định 12/2022/NĐ-CP. Kết '
                         'luận này không xác định mức phạt cụ thể của công ty.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 25,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Không quá 180 ngày đối với công việc của người quản lý '
                                                 'doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật '
                                                 'Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh '
                                                 'doanh tại doanh nghiệp;\n'
                                                 '2. Không quá 60 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở '
                                                 'lên;\n'
                                                 '3. Không quá 30 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công '
                                                 'nhân kỹ thuật, nhân',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-25'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 27,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Khi kết thúc thời gian thử việc, người sử dụng lao động '
                                                 'phải thông báo kết quả thử việc cho người lao động.\n'
                                                 'Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động '
                                                 'tiếp tục thực hiện hợp đồng lao động đã giao kết đối với '
                                                 'trường hợp thỏa thuận thử việc trong hợp đồng lao động '
                                                 'hoặc phải giao kết hợp đồng lao động đối với trường hợp '
                                                 'giao kết hợp đồng thử việc.\n'
                                                 'Trường hợp thử việc không đạt yêu cầu thì chấm dứt hợp '
                                                 'đồng lao động đã giao kết hoặc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 10,
                             'clause': 2,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Yêu cầu người lao động thử việc quá 01 lần đối với một '
                                                 'công việc;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-10'}],
  'keywords': ['thử việc lần 2', 'chỉ được thử việc một lần', 'Điều 25', 'Điều 27', 'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art25', 'labor_45_2019_qh14_art27', 'labor_12_2022_n_cp_art10'],
  'expected_answer_points': ['Chỉ một lần thử việc/một công việc.',
                             'Thông báo kết quả và xử lý hợp đồng theo khoản 1 Điều 27.',
                             'Hành vi thử quá một lần tại điểm a khoản 2 Điều 10.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa điểm xử phạt thử nhiều lần: điểm a; phân biệt khung phạt cá nhân và '
                                   'công ty. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_038',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Thành làm việc tại công ty cổ phần xây dựng được 3 năm (từ tháng 01/2021 đến tháng '
              '01/2024) và trong toàn bộ thời gian 3 năm này công ty đều đóng bảo hiểm thất nghiệp (BHTN) '
              'đầy đủ cho anh Thành. Nay hợp đồng hết hạn và hai bên đồng thuận chấm dứt HĐLĐ. Anh Thành yêu '
              'cầu công ty chi trả trợ cấp thôi việc cho 3 năm làm việc nhưng công ty từ chối. Công ty từ '
              'chối chi trả trợ cấp thôi việc có đúng luật không?',
  'ground_truth_answer': 'Công ty từ chối chi trả trợ cấp thôi việc là hoàn toàn đúng pháp luật. Theo khoản '
                         '2 Điều 46 Bộ luật Lao động 2019, thời gian làm việc để tính trợ cấp thôi việc là '
                         "tổng thời gian người lao động đã làm việc thực tế cho người sử dụng lao động 'trừ "
                         'đi thời gian người lao động đã tham gia bảo hiểm thất nghiệp theo quy định của '
                         "pháp luật về bảo hiểm thất nghiệp' và thời gian đã được chi trả trợ cấp thôi việc, "
                         'mất việc làm. Vì toàn bộ thời gian 3 năm làm việc của anh Thành công ty đã tham '
                         'gia BHTN đầy đủ, thời gian tính trợ cấp thôi việc của anh Thành tại công ty bằng 0 '
                         '(3 năm - 3 năm = 0). Do đó, công ty không có trách nhiệm chi trả trợ cấp thôi '
                         'việc. Kết luận này chỉ về trợ cấp thôi việc; không xác nhận điều kiện hưởng trợ '
                         'cấp thất nghiệp.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 46,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Thời gian làm việc để tính trợ cấp thôi việc là tổng thời '
                                                 'gian người lao động đã làm việc thực tế cho người sử dụng '
                                                 'lao động trừ đi thời gian người lao động đã tham gia bảo '
                                                 'hiểm thất nghiệp theo quy định của pháp luật về bảo hiểm '
                                                 'thất nghiệp và thời gian làm việc đã được người sử dụng '
                                                 'lao động chi trả trợ cấp thôi việc, trợ cấp mất việc làm.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-46'}],
  'keywords': ['trợ cấp thôi việc', 'thời gian đóng BHTN', 'loại trừ BHTN', 'Điều 46', 'từ chối đúng luật'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art46'],
  'expected_answer_points': ['Khoản 2 Điều 46 trừ thời gian BHTN.',
                             '3 năm thực tế - 3 năm BHTN = 0 năm tính trợ cấp thôi việc.',
                             'Không suy ra chắc chắn được hưởng trợ cấp thất nghiệp.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không bảo đảm hưởng trợ cấp thất nghiệp chỉ từ có thời gian đóng BHTN. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_039',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': "Nội quy công ty quy định: 'Nhân viên không mặc đồng phục vào thứ Hai sẽ bị phạt 200.000 "
              "đồng/lần khấu trừ trực tiếp vào tiền lương'. Trong tháng chị Vân quên mặc đồng phục 2 lần và "
              'bị phòng nhân sự trừ 400.000 đồng vào bảng lương. Quy định này của nội quy và việc trừ tiền '
              'của công ty có đúng pháp luật không?',
  'ground_truth_answer': 'Quy định phạt tiền vì không mặc đồng phục và trừ 400.000 đồng không phù hợp khoản '
                         '2 Điều 127 Bộ luật Lao động 2019, cấm dùng phạt tiền/cắt lương thay xử lý kỷ luật. '
                         'Khoản 1 Điều 102 chỉ cho khấu trừ để bồi thường thiệt hại tài sản theo Điều 129, '
                         'không phải để thu tiền phạt đồng phục. Điểm b khoản 3 Điều 19 Nghị định '
                         '12/2022/NĐ-CP xác định hành vi phạt tiền/cắt lương thay xử lý kỷ luật; các căn cứ '
                         'này đủ bác cách xử lý đã nêu, không tự xác định hệ quả vô hiệu của nội quy.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 127,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 102,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động chỉ được khấu trừ tiền lương của '
                                                 'người lao động để bồi thường thiệt hại do làm hư hỏng dụng '
                                                 'cụ, thiết bị, tài sản của người sử dụng lao động theo quy '
                                                 'định tại Điều 129 của Bộ luật này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102'},
                            {'law_id': '12/2022/NĐ-CP',
                             'article_number': 19,
                             'clause': 3,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ '
                                                 'luật lao động;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_12_2022_ND_CP::CHAP-II::ART-19'}],
  'keywords': ['phạt tiền không mặc đồng phục',
               'cắt lương',
               'khoản 2 Điều 127',
               'Điều 102',
               'Nghị định 12/2022'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art127',
                         'labor_45_2019_qh14_art102',
                         'labor_12_2022_n_cp_art19_part1',
                         'labor_12_2022_n_cp_art19_part2'],
  'expected_answer_points': ['Cấm phạt tiền thay kỷ luật theo khoản 2 Điều 127.',
                             'Điều 102 không cho khấu trừ vì đồng phục.',
                             'Không thêm hệ quả vô hiệu hoặc mức phạt thiếu phân biệt chủ thể.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ vô hiệu và mức phạt nhầm chủ thể/biện pháp chưa dẫn; tập trung hành '
                                   'vi bị cấm. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_040',
  'domain': 'lao_dong',
  'question_type': 'scenario',
  'question': 'Anh Đức là công nhân xây dựng, tự ý nghỉ việc không đến công trường liên tiếp 7 ngày làm việc '
              'mà không xin phép và không có bất kỳ lý do chính đáng nào. Quản đốc công trường tức giận gửi '
              'tin nhắn qua Zalo thông báo anh Đức đã bị sa thải ngay lập tức mà không lập biên bản và không '
              'tổ chức phiên họp kỷ luật. Việc sa thải qua tin nhắn Zalo của công ty có đúng trình tự pháp '
              'luật không?',
  'ground_truth_answer': 'Không đúng trình tự xử lý kỷ luật sa thải. Khoản 4 Điều 125 Bộ luật Lao động 2019 '
                         'nêu ngưỡng nghỉ không có lý do chính đáng; nhưng có căn cứ về hành vi không thay '
                         'cho thủ tục. Điều 122 và Điều 70 Nghị định 145/2020/NĐ-CP yêu cầu chứng minh lỗi, '
                         'thông báo/họp xử lý kỷ luật theo khoản 2, lập biên bản cuộc họp theo khoản 3 và '
                         'ban hành/gửi quyết định đúng thẩm quyền, thời hiệu theo khoản 4. Nếu phát hiện sau '
                         'thời điểm vi phạm thì khoản 1 Điều 70 yêu cầu thu thập chứng cứ, không mặc định '
                         'luôn phải lập biên bản ngay lúc vi phạm. Chỉ nhắn tin sa thải và không họp không '
                         'đáp ứng các bước này. Đây là đánh giá về kỷ luật sa thải, không đánh đồng với '
                         'quyền đơn phương chấm dứt hợp đồng khác.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 122,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Việc xử lý kỷ luật lao động được quy định như sau:\n'
                                                 'a) Người sử dụng lao động phải chứng minh được lỗi của '
                                                 'người lao động;\n'
                                                 'b) Phải có sự tham gia của tổ chức đại diện người lao động '
                                                 'tại cơ sở mà người lao động đang bị xử lý kỷ luật là thành '
                                                 'viên;\n'
                                                 'c) Người lao động phải có mặt và có quyền tự bào chữa, nhờ '
                                                 'luật sư hoặc tổ chức đại diện người lao động bào chữa; '
                                                 'trường hợp là người chưa đủ 15 tuổi thì phải có sự tham '
                                                 'gia của người đại diện theo pháp',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-122'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 125,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động tự ý bỏ việc 05 ngày cộng dồn trong thời '
                                                 'hạn 30 ngày hoặc 20 ngày cộng dồn trong thời hạn 365 ngày '
                                                 'tính từ ngày đầu tiên tự ý bỏ việc mà không có lý do chính '
                                                 'đáng.\n'
                                                 'Trường hợp được coi là có lý do chính đáng bao gồm thiên '
                                                 'tai, hỏa hoạn, bản thân, thân nhân bị ốm có xác nhận của '
                                                 'cơ sở khám bệnh, chữa bệnh có thẩm quyền và trường hợp '
                                                 'khác được quy định trong nội quy lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-125'},
                            {'law_id': '145/2020/NĐ-CP',
                             'article_number': 70,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khi phát hiện người lao động có hành vi vi phạm kỷ luật '
                                                 'lao động tại thời điểm xảy ra hành vi vi phạm, người sử '
                                                 'dụng lao động tiến hành lập biên bản vi phạm và thông báo '
                                                 'đến tổ chức đại diện người lao động tại cơ sở mà người lao '
                                                 'động là thành viên, người đại diện theo pháp luật của '
                                                 'người lao động chưa đủ 15 tuổi. Trường hợp người sử dụng '
                                                 'lao động phát hiện hành vi vi phạm kỷ luật lao động sau '
                                                 'thời điểm hành vi vi phạm đã xảy ra thì thực hiện',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-70'}],
  'keywords': ['sa thải qua tin nhắn Zalo',
               'bỏ việc 7 ngày',
               'Điều 125',
               'trình tự thủ tục Điều 122',
               'Nghị định 145/2020'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art122',
                         'labor_45_2019_qh14_art125',
                         'labor_145_2020_n_cp_art70_part1',
                         'labor_145_2020_n_cp_art70_part2'],
  'expected_answer_points': ['Căn cứ hành vi theo khoản 4 Điều 125 không thay thủ tục.',
                             'Thông báo và họp, biên bản, quyết định theo Điều 70.',
                             'Phát hiện sau thì thu thập chứng cứ; không luôn đòi biên bản tại thời điểm vi '
                             'phạm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Phân biệt phát hiện sau và lập biên bản tại thời điểm; thêm khoản về '
                                   'quyết định. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'LD_041',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Thủ tục xin cấp thẻ cư trú vĩnh viễn và giấy phép lao động tự do tại các nước thành viên Liên '
              'minh Châu Âu (EU) theo Chỉ thị Thẻ Xanh (EU Blue Card) được quy định như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['thẻ cư trú', 'EU Blue Card', 'Chỉ thị Liên minh Châu Âu', 'lao động EU', 'ngoài phạm vi'],
  'relevant_chunk_ids': [],
  'expected_answer_points': ['Xác định yêu cầu không có đủ nguồn trong corpus 15 văn bản.',
                             'Từ chối suy đoán điều kiện, thủ tục hoặc số liệu pháp lý bên ngoài corpus.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': 'out_of_scope',
                          'expected_citation_required': False,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy '
                                   'trình bên ngoài. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_042',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Mức trích nộp bảo hiểm an sinh xã hội và chế độ trợ cấp hưu trí Nenkin đối với lao động người '
              'nước ngoài làm việc tại Nhật Bản được tính như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['bảo hiểm Nenkin', 'Nhật Bản', 'hưu trí Nhật Bản', 'ngoài phạm vi'],
  'relevant_chunk_ids': [],
  'expected_answer_points': ['Xác định yêu cầu không có đủ nguồn trong corpus 15 văn bản.',
                             'Từ chối suy đoán điều kiện, thủ tục hoặc số liệu pháp lý bên ngoài corpus.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': 'out_of_scope',
                          'expected_citation_required': False,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy '
                                   'trình bên ngoài. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_043',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Thời gian nghỉ thai sản hưởng nguyên lương và mức trợ cấp chăm sóc con nhỏ của lao động nữ '
              'theo Luật Việc làm Liên bang Canada (Employment Insurance Maternity and Parental Benefits) '
              'quy định bao nhiêu tuần?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['thai sản Canada', 'Employment Insurance', 'luật việc làm Canada', 'ngoài phạm vi'],
  'relevant_chunk_ids': [],
  'expected_answer_points': ['Xác định yêu cầu không có đủ nguồn trong corpus 15 văn bản.',
                             'Từ chối suy đoán điều kiện, thủ tục hoặc số liệu pháp lý bên ngoài corpus.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': 'out_of_scope',
                          'expected_citation_required': False,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy '
                                   'trình bên ngoài. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_044',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Quy định về độ tuổi nghỉ hưu bắt buộc và chế độ tiền lương hưu trí của người lao động tại '
              'bang California Hoa Kỳ theo Đạo luật An sinh Xã hội liên bang (Social Security Act) như thế '
              'nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['tuổi nghỉ hưu Hoa Kỳ', 'Social Security Act', 'California', 'ngoài phạm vi'],
  'relevant_chunk_ids': [],
  'expected_answer_points': ['Xác định yêu cầu không có đủ nguồn trong corpus 15 văn bản.',
                             'Từ chối suy đoán điều kiện, thủ tục hoặc số liệu pháp lý bên ngoài corpus.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': 'out_of_scope',
                          'expected_citation_required': False,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy '
                                   'trình bên ngoài. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_045',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Quy trình xử lý kỷ luật giáng cấp bậc hàm và tước danh hiệu quân nhân trong Quân đội nhân dân '
              'Việt Nam được tiến hành theo các bước nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['kỷ luật quân nhân', 'giáng cấp bậc hàm', 'Bộ Quốc phòng', 'ngoài phạm vi'],
  'relevant_chunk_ids': [],
  'expected_answer_points': ['Xác định yêu cầu không có đủ nguồn trong corpus 15 văn bản.',
                             'Từ chối suy đoán điều kiện, thủ tục hoặc số liệu pháp lý bên ngoài corpus.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'out_of_scope',
                          'expected_citation_required': False,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy '
                                   'trình bên ngoài. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_046',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Tôi làm việc ở công ty được một thời gian và vừa nghỉ việc, công ty có trách nhiệm trả trợ '
              'cấp thôi việc cho tôi hay không?',
  'ground_truth_answer': 'Không đủ dữ kiện. Điều 46 Bộ luật Lao động 2019 yêu cầu biết có làm việc thường '
                         'xuyên từ đủ 12 tháng không; việc chấm dứt có thuộc các khoản Điều 34 được liệt kê '
                         'không; có đủ điều kiện hưởng lương hưu hoặc thuộc điểm e khoản 1 Điều 36 không; '
                         'thời gian thực tế, BHTN và đã được trả trợ cấp là bao nhiêu. Chưa có các dữ kiện '
                         'này nên chưa xác định quyền hưởng và số tiền; không đồng nhất chỉ đủ tuổi hưu với '
                         'đủ điều kiện hưởng lương hưu.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 46,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Khi hợp đồng lao động chấm dứt theo quy định tại các '
                                                 'khoản 1, 2, 3, 4, 6, 7, 9 và 10 Điều 34 của Bộ luật này '
                                                 'thì người sử dụng lao động có trách nhiệm trả trợ cấp thôi '
                                                 'việc cho người lao động đã làm việc thường xuyên cho mình '
                                                 'từ đủ 12 tháng trở lên, mỗi năm làm việc được trợ cấp một '
                                                 'nửa tháng tiền lương, trừ trường hợp đủ điều kiện hưởng '
                                                 'lương hưu theo quy định của pháp luật về bảo hiểm xã hội '
                                                 'và trường hợp quy định tại điểm e khoản 1 Điều 36',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-46'}],
  'keywords': ['trợ cấp thôi việc', 'thiếu dữ kiện', 'thời gian làm việc', 'lý do nghỉ việc', 'Điều 46'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art46'],
  'expected_answer_points': ['Nêu rõ chưa đủ căn cứ/dữ kiện để kết luận.',
                             'Chỉ ra các dữ kiện cần bổ sung theo Điều 46: thời gian làm việc (đủ 12 tháng '
                             'chưa), lý do nghỉ việc, thời gian đã đóng BHTN.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không coi đủ tuổi hưu là tự động mất trợ cấp. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'LD_047',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Công ty tự ý khấu trừ 500.000 đồng vào lương tháng này của tôi. Chỉ với số tiền đó, có thể '
              'kết luận khoản khấu trừ trái pháp luật không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện. Khoản 1 Điều 102 Bộ luật Lao động 2019 chỉ cho khấu trừ để bồi '
                         'thường thiệt hại tài sản theo Điều 129, khoản 2 cho biết lý do, khoản 3 giới hạn '
                         '30% lương sau các khoản trích nộp. Khoản 2 Điều 127 cấm phạt tiền/cắt lương thay '
                         'kỷ luật. Cần biết lý do khấu trừ, căn cứ bồi thường và số lương sau trích nộp để '
                         'tính tỷ lệ; chỉ 500.000 đồng chưa đủ để kết luận hợp pháp hay trái pháp luật.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 102,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Người sử dụng lao động chỉ được khấu trừ tiền lương của '
                                                 'người lao động để bồi thường thiệt hại do làm hư hỏng dụng '
                                                 'cụ, thiết bị, tài sản của người sử dụng lao động theo quy '
                                                 'định tại Điều 129 của Bộ luật này.\n'
                                                 '2. Người lao động có quyền được biết lý do khấu trừ tiền '
                                                 'lương của mình.\n'
                                                 '3. Mức khấu trừ tiền lương hằng tháng không được quá 30% '
                                                 'tiền lương thực trả hằng tháng của người lao động sau khi '
                                                 'trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 127,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127'}],
  'keywords': ['khấu trừ 500k', 'thiếu dữ kiện', 'Điều 102', 'Điều 127', 'bồi thường hay phạt tiền'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art102', 'labor_45_2019_qh14_art127'],
  'expected_answer_points': ['Chưa đủ dữ kiện để kết luận việc khấu trừ là đúng hay sai.',
                             'Nêu rõ các căn cứ pháp lý: Điều 102 (khấu trừ bồi thường) và Điều 127 (cấm '
                             'phạt tiền, cắt lương).',
                             'Chỉ ra dữ kiện còn thiếu: nguyên nhân khấu trừ là gì, tỷ lệ so với lương thực '
                             'lĩnh.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Câu hỏi khả năng khiếu nại khác với đánh giá hợp pháp khấu trừ. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'LD_048',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Tôi được phân công làm việc thêm giờ vào ngày Chủ nhật thì tiền lương làm thêm giờ được nhân '
              'hệ số bao nhiêu phần trăm?',
  'ground_truth_answer': 'Chưa đủ dữ kiện xác định hệ số. Khoản 2 Điều 111 Bộ luật Lao động 2019 cho phép '
                         'ngày nghỉ tuần là Chủ nhật hoặc ngày khác và phải ghi trong nội quy. Theo Điều 98, '
                         'làm thêm ngày thường ít nhất 150%, ngày nghỉ tuần ít nhất 200%, ngày lễ/nghỉ hưởng '
                         'lương ít nhất 300% với lưu ý tiền lương ngày lễ đối với người hưởng lương ngày. '
                         'Cần biết lịch nghỉ tuần, ngày cụ thể có trùng lễ không và có làm ban đêm không '
                         '(khoản 2, 3 Điều 98). Không thể chỉ từ chữ Chủ nhật kết luận 150% hay 200%.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 98,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Người lao động làm thêm giờ được trả lương tính theo '
                                                 'đơn giá tiền lương hoặc tiền lương thực trả theo công việc '
                                                 'đang làm như sau:\n'
                                                 'a) Vào ngày thường, ít nhất bằng 150%;\n'
                                                 'b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%;\n'
                                                 'c) Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít '
                                                 'nhất bằng 300% chưa kể tiền lương ngày lễ, tết, ngày nghỉ '
                                                 'có hưởng lương đối với người lao động hưởng lương ngày.\n'
                                                 '2. Người lao động làm việc vào ban đêm thì được trả thêm '
                                                 'ít',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VI::ART-98'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 111,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người sử dụng lao động có quyền quyết định sắp xếp ngày '
                                                 'nghỉ hằng tuần vào ngày Chủ nhật hoặc ngày xác định khác '
                                                 'trong tuần nhưng phải ghi vào nội quy lao động.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-111'}],
  'keywords': ['làm thêm Chủ nhật',
               'hệ số lương',
               'thiếu dữ kiện',
               'ngày nghỉ hằng tuần',
               'Điều 98',
               'Điều 111'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art98', 'labor_45_2019_qh14_art111'],
  'expected_answer_points': ['Thiếu lịch nghỉ hằng tuần.',
                             'Thiếu ngày cụ thể có trùng lễ và yếu tố ban đêm.',
                             'Nêu các mức tối thiểu có điều kiện theo Điều 98, không chốt một hệ số.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Loại giả định Chủ nhật không trùng lễ và không làm đêm khi dữ kiện còn '
                                   'thiếu. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) '
                                   'chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ '
                                   'căn cứ về cá nhân.'}},
 {'id': 'LD_049',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Công ty có quyền đơn phương chấm dứt hợp đồng lao động khi tôi đang điều trị bệnh tại bệnh '
              'viện hay không?',
  'ground_truth_answer': 'Không đủ thông tin. Khoản 1 Điều 37 Bộ luật Lao động 2019 bảo vệ người đang điều '
                         'trị theo chỉ định cơ sở có thẩm quyền, trừ điểm b khoản 1 Điều 36. Ngoại lệ đó yêu '
                         'cầu khả năng lao động chưa hồi phục sau điều trị liên tục 12 tháng với HĐLĐ không '
                         'xác định hạn, 06 tháng với HĐLĐ từ 12 đến 36 tháng, hoặc quá nửa thời hạn với HĐLĐ '
                         'dưới 12 tháng. Cần biết loại/thời hạn hợp đồng, thời gian và chỉ định điều trị, '
                         'khả năng hồi phục; chưa thể kết luận công ty có quyền chấm dứt.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 36,
                             'clause': 1,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Người lao động bị ốm đau, tai nạn đã điều trị 12 tháng '
                                                 'liên tục đối với người làm việc theo hợp đồng lao động '
                                                 'không xác định thời hạn hoặc đã điều trị 06 tháng liên tục '
                                                 'đối với người làm việc theo hợp đồng lao động xác định '
                                                 'thời hạn có thời hạn từ 12 tháng đến 36 tháng hoặc quá nửa '
                                                 'thời hạn hợp đồng lao động đối với người làm việc theo hợp '
                                                 'đồng lao động xác định thời hạn có thời hạn dưới 12 tháng '
                                                 'mà khả năng lao động chưa hồi phục.\n'
                                                 'Khi sức khỏe',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-36'},
                            {'law_id': '45/2019/QH14',
                             'article_number': 37,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Người lao động ốm đau hoặc bị tai nạn, bệnh nghề nghiệp '
                                                 'đang điều trị, điều dưỡng theo chỉ định của cơ sở khám '
                                                 'bệnh, chữa bệnh có thẩm quyền, trừ trường hợp quy định tại '
                                                 'điểm b khoản 1 Điều 36 của Bộ luật này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-37'}],
  'keywords': ['nghỉ ốm điều trị', 'đơn phương chấm dứt', 'thiếu dữ kiện', 'Điều 36', 'Điều 37'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art36', 'labor_45_2019_qh14_art37'],
  'expected_answer_points': ['Nguyên tắc bảo vệ theo khoản 1 Điều 37.',
                             'Ngoại lệ có điều kiện chưa hồi phục: 12 tháng, 06 tháng, quá nửa hạn tương ứng '
                             'đúng ba loại HĐLĐ.',
                             'Yêu cầu bổ sung dữ kiện trước khi kết luận.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Làm rõ nhóm dưới 12 tháng trong ngoại lệ điều trị và không gộp mọi hợp '
                                   'đồng xác định hạn. Xem docs/benchmark_150_legal_audit.json. Các trích '
                                   'dẫn (nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải '
                                   'kết luận đủ căn cứ về cá nhân.'}},
 {'id': 'LD_050',
  'domain': 'lao_dong',
  'question_type': 'negative',
  'question': 'Theo Bộ luật Lao động 2019, thời gian thử việc tối đa đối với sinh viên mới tốt nghiệp đại '
              'học là 180 ngày có đúng không?',
  'ground_truth_answer': 'Không thể khẳng định 180 ngày chỉ vì mới tốt nghiệp đại học. Điều 25 Bộ luật Lao '
                         'động 2019 phân loại theo công việc: khoản 1 tối đa 180 ngày cho người quản lý '
                         'doanh nghiệp; khoản 2 tối đa 60 ngày cho công việc cần trình độ từ cao đẳng; khoản '
                         '3 tối đa 30 ngày cho nhóm trung cấp, kỹ thuật, nghiệp vụ; khoản 4 tối đa 06 ngày '
                         'làm việc cho công việc khác. Đề bài chưa cho tính chất, yêu cầu của công việc, nên '
                         'cũng chưa thể chốt 60 ngày chỉ từ bằng đại học.',
  'ground_truth_articles': [{'law_id': '45/2019/QH14',
                             'article_number': 25,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Không quá 180 ngày đối với công việc của người quản lý '
                                                 'doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật '
                                                 'Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh '
                                                 'doanh tại doanh nghiệp;\n'
                                                 '2. Không quá 60 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở '
                                                 'lên;\n'
                                                 '3. Không quá 30 ngày đối với công việc có chức danh nghề '
                                                 'nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công '
                                                 'nhân kỹ thuật, nhân',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-25'}],
  'keywords': ['thử việc', 'yêu cầu công việc', 'thiếu dữ kiện', 'Điều 25'],
  'relevant_chunk_ids': ['labor_45_2019_qh14_art25'],
  'expected_answer_points': ['Bác việc mặc định 180 ngày theo bằng cấp.',
                             '180 ngày gắn với công việc quản lý; 60 ngày gắn với yêu cầu công việc từ cao '
                             'đẳng.',
                             'Thiếu mô tả công việc nên không chốt thời hạn.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không suy thời gian thử việc từ bằng cấp cá nhân; negative đòi nhận diện '
                                   'thiếu thông tin công việc. Xem docs/benchmark_150_legal_audit.json. Các '
                                   'trích dẫn (nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không '
                                   'phải kết luận đủ căn cứ về cá nhân.'}}]
