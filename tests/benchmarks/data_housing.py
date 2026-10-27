"""Snapshot questions rebound to official original sources on 2026-10-26."""

HOUSING_QUESTIONS = [{'id': 'TT_001',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Trong bài đọc snapshot văn bản (không phải xác nhận pháp luật tại ngày đánh giá), khoản 5 '
              'Điều 1 bản gốc Thông tư 25/2018/TT-BCT trong corpus quy định những trường hợp mua điện cho '
              'sinh viên/người lao động thuê nhà nào? Bảng Quyết định 2699/QĐ-BCT ngày 11/10/2024 trong '
              'corpus ghi giá bậc 3 chưa thuế bao nhiêu? Có thể mặc định 2.271 đồng/kWh cho mọi người thuê '
              'và mọi thời kỳ không?',
  'ground_truth_answer': 'Trong bản gốc Thông tư 25/2018 thuộc corpus: hợp đồng thuê từ 12 tháng trở lên và '
                         'có đăng ký tạm trú thì chủ nhà trực tiếp ký hoặc đại diện bên thuê ký hợp đồng mua '
                         'bán điện, với cam kết thanh toán của chủ nhà. Thuê dưới 12 tháng VÀ chủ nhà không '
                         'kê khai đầy đủ số người thì áp giá sinh hoạt bậc 3 cho toàn bộ sản lượng công tơ. '
                         'Nếu kê khai đủ, bên bán điện cấp định mức theo chứng từ tạm trú: 4 người một hộ, '
                         '1/2/3 người tương ứng 1/4, 1/2, 3/4 định mức; thay đổi số người phải thông báo. '
                         'Bảng Quyết định 2699 ngày 11/10/2024 ghi bậc 3 là 2.271 đồng/kWh, chưa VAT. Không '
                         'mặc định giá đó cho mọi người thuê hay mọi kỳ; đây là hai bản văn snapshot khác '
                         'thời điểm, corpus chưa đủ lịch sử sửa đổi/chuyển tiếp để xác nhận kết hợp áp dụng '
                         'cho một hóa đơn cụ thể hoặc kết luận mọi trường hợp thu 4.000 đồng đều vi phạm.',
  'ground_truth_articles': [{'law_id': '25/2018/TT-BCT',
                             'article_number': 1,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Sửa đổi Điểm c Khoản 4 Điều 10 như sau:\n'
                                                 '"c) Trường hợp cho sinh viên và người lao động thuê nhà '
                                                 '(bên thuê nhà không phải là một hộ gia đình):\n'
                                                 '- Đối với trường hợp bên thuê nhà có hợp đồng thuê nhà từ '
                                                 '12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực '
                                                 'tiếp ký hợp đồng mua bán điện hoặc đại diện bên thuê nhà '
                                                 'ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện '
                                                 'của chủ nhà);\n'
                                                 '- Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ '
                                                 'nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_25_2018_TT_BCT::ART-1'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 1,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá bán điện quy định tại Phụ lục kèm theo Quyết định này '
                                                 'chưa bao gồm thuế giá trị gia tăng.',
                             'source_record_id': 'DOC::QD_2699_QD_BCT::ART-1',
                             'record_type': 'article'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 'PL',
                             'clause': None,
                             'point': None,
                             'annex': 'Phụ lục',
                             'supporting_quote': '4.1\tGiá bán lẻ điện sinh hoạt\t\n'
                                                 '\tBậc 1: Cho kWh từ 0 - 50\t1.893\n'
                                                 '\tBậc 2: Cho kWh từ 51 - 100\t1.956\n'
                                                 '\tBậc 3: Cho kWh từ 101 - 200\t2.271\n'
                                                 '\tBậc 4: Cho kWh từ 201 - 300\t2.860\n'
                                                 '\tBậc 5: Cho kWh từ 301 - 400\t3.197\n'
                                                 '\tBậc 6: Cho kWh từ 401 trở lên\t3.302',
                             'record_type': 'annex',
                             'source_record_id': 'QD_2699_QD_BCT::SUPPLEMENT::31'}],
  'keywords': ['giá điện phòng trọ',
               '4.000 đồng/kWh',
               'giá điện bậc 3',
               '2.271 đồng/kWh',
               'Thông tư 25/2018',
               'Quyết định 2699/QĐ-BCT'],
  'relevant_chunk_ids': ['housing_25_2018_tt_bct_art1_part3',
                         'housing_2699_q_bct_art1',
                         'housing_2699_q_bct_annex_artpl_part1',
                         'housing_2699_q_bct_annex_artpl_part2',
                         'housing_2699_q_bct_annex_artpl_part3'],
  'expected_answer_points': ['Hợp đồng từ 12 tháng và tạm trú: hình thức ký hợp đồng điện, có cam kết thanh '
                             'toán.',
                             'Dưới 12 tháng VÀ không kê khai đủ số người: bậc 3 toàn bộ công tơ.',
                             'Kê khai đủ: định mức 4 người/hộ và các tỷ lệ lẻ, thông báo khi thay đổi.',
                             'Bảng 11/10/2024: 2.271 đồng/kWh chưa VAT.',
                             'Hai snapshot riêng; chưa xác minh lịch sử/chuyển tiếp, không mặc định giá cho '
                             'mọi người/thời kỳ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Không coi 2.271 là '
                                   'giá mọi trường hợp; tách snapshot bản gốc 2018 và bảng 2024, không chứng '
                                   'nhận áp dụng kết hợp. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_002',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Hợp đồng thuê nhà ở giữa cá nhân với cá nhân có bắt buộc phải công chứng hoặc chứng thực '
              'không và thời điểm có hiệu lực của hợp đồng là khi nào?',
  'ground_truth_answer': 'Theo khoản 2 Điều 164 Luật Nhà ở 2023, hợp đồng thuê nhà ở giữa các cá nhân không '
                         'bắt buộc phải công chứng, chứng thực, trừ trường hợp các bên có nhu cầu. Hợp đồng '
                         'chỉ bắt buộc phải được lập thành văn bản (Điều 163). Về thời điểm có hiệu lực: '
                         'Theo khoản 2 Điều 164 Luật Nhà ở 2023, trường hợp hợp đồng không bắt buộc phải '
                         'công chứng, chứng thực thì thời điểm có hiệu lực của hợp đồng là do các bên thỏa '
                         'thuận; trường hợp các bên không có thỏa thuận thì thời điểm có hiệu lực là thời '
                         'điểm ký kết hợp đồng.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 163,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Họ và tên của cá nhân, tên của tổ chức và địa chỉ của '
                                                 'các bên;\n'
                                                 '2. Mô tả đặc điểm của nhà ở giao dịch và đặc điểm của thửa '
                                                 'đất ở gắn với nhà ở đó.\n'
                                                 'Đối với hợp đồng mua bán, hợp đồng thuê mua căn hộ chung '
                                                 'cư thì các bên phải ghi rõ phần sở hữu chung, sử dụng '
                                                 'chung; thời hạn sử dụng nhà chung cư theo hồ sơ thiết kế; '
                                                 'diện tích sử dụng thuộc quyền sở hữu riêng; diện tích sàn '
                                                 'căn hộ; mục đích sử dụng của phần sở hữu chung, sử dụng '
                                                 'chung trong nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-163'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 164,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp tổ chức tặng cho nhà tình nghĩa, nhà tình '
                                                 'thương, nhà đại đoàn kết; mua bán, thuê mua nhà ở thuộc '
                                                 'tài sản công; mua bán, thuê mua nhà ở mà một bên là tổ '
                                                 'chức, bao gồm: nhà ở xã hội, nhà ở cho lực lượng vũ trang '
                                                 'nhân dân, nhà ở phục vụ tái định cư; góp vốn bằng nhà ở mà '
                                                 'có một bên là tổ chức; thuê, mượn, ở nhờ, ủy quyền quản lý '
                                                 'nhà ở thì không phải thực hiện công chứng, chứng thực hợp '
                                                 'đồng, trừ trường hợp các bên có nhu cầu.\n'
                                                 'Đối với',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-164'}],
  'keywords': ['công chứng hợp đồng thuê nhà',
               'không bắt buộc công chứng',
               'thời điểm có hiệu lực',
               'Điều 163',
               'Điều 164 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art163', 'housing_27_2023_qh15_art164'],
  'expected_answer_points': ['Thuê nhà không bắt buộc công chứng/chứng thực trừ nhu cầu các bên.',
                             'Lập văn bản theo Điều 163.',
                             'Hiệu lực do thỏa thuận hoặc ký kết theo khoản 2 Điều 164.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Thời điểm hiệu lực nằm ngay khoản 2 Điều 164, không phải khoản 3. Rubric '
                                   'thời điểm hiệu lực đúng khoản 2 Điều 164. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_003',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Quy định về mục đích đặt cọc và phương thức xử lý tiền đặt cọc khi giao kết hoặc thực hiện '
              'hợp đồng thuê nhà theo Bộ luật Dân sự 2015 như thế nào?',
  'ground_truth_answer': 'Theo Điều 328 Bộ luật Dân sự 2015: Đặt cọc là việc một bên giao cho bên kia một '
                         'khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị khác trong một thời hạn để '
                         'bảo đảm giao kết hoặc thực hiện hợp đồng. Xử lý tài sản đặt cọc: 1) Trường hợp hợp '
                         'đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc '
                         'hoặc được trừ để thực hiện nghĩa vụ trả tiền; 2) Nếu bên đặt cọc từ chối việc giao '
                         'kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc; 3) Nếu bên '
                         'nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt '
                         'cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc (trừ '
                         'trường hợp có thỏa thuận khác).',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Đặt cọc là việc một bên (sau đây gọi là bên đặt cọc) '
                                                 'giao cho bên kia (sau đây gọi là bên nhận đặt cọc) một '
                                                 'khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị '
                                                 'khác (sau đây gọi chung là tài sản đặt cọc) trong một thời '
                                                 'hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.\n'
                                                 '2. Trường hợp hợp đồng được giao kết, thực hiện thì tài '
                                                 'sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để '
                                                 'thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'}],
  'keywords': ['đặt cọc thuê nhà', 'Điều 328 Bộ luật Dân sự', 'xử lý tiền cọc', 'phạt cọc', 'hoàn trả cọc'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art328'],
  'expected_answer_points': ['Mục đích bảo đảm giao kết hoặc thực hiện hợp đồng.',
                             'Thực hiện hợp đồng: trả hoặc trừ nghĩa vụ tiền.',
                             'Bên đặt cọc từ chối giao kết/thực hiện: cọc thuộc bên nhận; bên nhận từ chối: '
                             'trả cọc và khoản tương đương, trừ thỏa thuận khác.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không thay từ chối giao kết/thực hiện bằng mọi vi phạm trong rubric. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_004',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Bên cho thuê nhà ở có những quyền cơ bản nào theo quy định của Luật Nhà ở 2023?',
  'ground_truth_answer': 'Theo Điều 170 Luật Nhà ở 2023, các bên thỏa thuận thời hạn, giá và hình thức trả '
                         'tiền; khoản 2 có trường hợp điều chỉnh giá khi cải tạo được bên thuê đồng ý và đáp '
                         'ứng điều kiện thời gian còn lại. Điều 481 Bộ luật Dân sự 2015 yêu cầu trả đủ tiền '
                         'đúng hạn; Điều 479 yêu cầu bảo quản, bồi thường hư hỏng và loại trừ hao mòn tự '
                         'nhiên; Điều 480 yêu cầu dùng đúng mục đích; Điều 482 quy định trả lại tài sản. Bên '
                         'cho thuê có quyền đơn phương chấm dứt trong các trường hợp khoản 2 Điều 172, tuân '
                         'thủ báo trước tại khoản 4. Không tự mở rộng thành quyền thu hồi bất kỳ lúc nào.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê và bên thuê nhà ở được thỏa thuận về thời '
                                                 'hạn thuê, giá thuê và hình thức trả tiền thuê nhà ở theo '
                                                 'định kỳ hoặc trả một lần; trường hợp Nhà nước có quy định '
                                                 'về giá thuê nhà ở thì các bên phải thực hiện theo quy định '
                                                 'đó.\n'
                                                 '2. Trường hợp bên cho thuê thực hiện cải tạo nhà ở và được '
                                                 'bên thuê đồng ý thì bên cho thuê được quyền điều chỉnh giá '
                                                 'thuê nhà ở nếu thời gian cho thuê còn lại từ một phần ba '
                                                 'thời hạn của hợp đồng thuê nhà ở trở',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện '
                                                 'hợp đồng thuê nhà ở và thu hồi nhà ở đang cho thuê khi '
                                                 'thuộc một trong các trường hợp sau đây:\n'
                                                 'a) Bên cho thuê nhà ở thuộc tài sản công, nhà ở xã hội, '
                                                 'nhà ở cho lực lượng vũ trang nhân dân, nhà lưu trú công '
                                                 'nhân trong khu công nghiệp cho thuê không đúng thẩm quyền '
                                                 'hoặc không đúng đối tượng hoặc không đủ điều kiện theo quy '
                                                 'định của pháp luật về nhà ở;\n'
                                                 'b) Bên thuê không trả đủ tiền thuê nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa '
                                                 'chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. Bên '
                                                 'thuê không chịu trách nhiệm về những hao mòn tự nhiên do '
                                                 'sử dụng tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 480,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải sử dụng tài sản thuê theo đúng công dụng '
                                                 'của tài sản và đúng mục đích đã thoả thuận.\n'
                                                 '2. Trường hợp bên thuê sử dụng tài sản không đúng mục '
                                                 'đích, không đúng công dụng thì bên cho thuê có quyền đơn '
                                                 'phương chấm dứt thực hiện hợp đồng và yêu cầu bồi thường '
                                                 'thiệt hại.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-480'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 481,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả đủ tiền thuê đúng thời hạn đã thoả '
                                                 'thuận; nếu không có thoả thuận về thời hạn trả tiền thuê '
                                                 'thì thời hạn trả tiền thuê được xác định theo tập quán nơi '
                                                 'trả tiền; nếu không thể xác định được thời hạn theo tập '
                                                 'quán thì bên thuê phải trả tiền khi trả lại tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-481'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 482,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả lại tài sản thuê trong tình trạng như '
                                                 'khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình '
                                                 'trạng đã thoả thuận; nếu giá trị của tài sản thuê bị giảm '
                                                 'sút so với tình trạng khi nhận thì bên cho thuê có quyền '
                                                 'yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482'}],
  'keywords': ['quyền của bên cho thuê',
               'Điều 170',
               'Điều 172 Luật Nhà ở 2023',
               'Điều 481 BLDS',
               'nhận lại nhà thuê'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art170',
                         'housing_27_2023_qh15_art172',
                         'housing_91_2015_qh13_art479',
                         'housing_91_2015_qh13_art480',
                         'housing_91_2015_qh13_art481',
                         'housing_91_2015_qh13_art482'],
  'expected_answer_points': ['Các thỏa thuận và điều chỉnh giá có điều kiện tại Điều 170.',
                             'Quyền đòi tiền đúng hạn, bảo quản/bồi thường và hoàn trả theo BLDS.',
                             'Đơn phương chấm dứt trong trường hợp khoản 2 và báo trước khoản 4 Điều 172.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Thu hẹp quyền bên cho thuê đúng các '
                                   'điều được dẫn, thêm Điều 482. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_005',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Theo các Điều 476, 477, 478 Bộ luật Dân sự 2015, bên cho thuê có nghĩa vụ gì về giao nhà, giá '
              'trị sử dụng và quyền sử dụng ổn định của bên thuê?',
  'ground_truth_answer': 'Điều 476 yêu cầu giao đúng số lượng, chất lượng, tình trạng, thời điểm, địa điểm '
                         'và cung cấp thông tin sử dụng cần thiết. Điều 477 yêu cầu bảo đảm tài sản phù hợp '
                         'thỏa thuận/mục đích trong thời gian thuê, sửa chữa hư hỏng trừ sửa chữa nhỏ theo '
                         'tập quán bên thuê phải làm. Điều 478 yêu cầu bảo đảm quyền sử dụng ổn định; khi '
                         'tranh chấp sở hữu làm bên thuê không sử dụng ổn định thì bên thuê có quyền đơn '
                         'phương chấm dứt và yêu cầu bồi thường.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 476,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải giao tài sản cho bên thuê đúng số '
                                                 'lượng, chất lượng, chủng loại, tình trạng, thời điểm, địa '
                                                 'điểm đã thoả thuận và cung cấp thông tin cần thiết về việc '
                                                 'sử dụng tài sản đó.\n'
                                                 '2. Trường hợp bên cho thuê chậm giao tài sản thì bên thuê '
                                                 'có thể gia hạn giao tài sản hoặc hủy bỏ hợp đồng và yêu '
                                                 'cầu bồi thường thiệt hại; nếu tài sản thuê không đúng chất '
                                                 'lượng như thoả thuận thì bên thuê có quyền yêu cầu bên cho '
                                                 'thuê sửa chữa, giảm giá',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-476'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 477,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng '
                                                 'như đã thoả thuận, phù hợp với mục đích thuê trong suốt '
                                                 'thời gian cho thuê; phải sửa chữa những hư hỏng, khuyết '
                                                 'tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên '
                                                 'thuê phải tự sửa chữa.\n'
                                                 '2. Trường hợp tài sản thuê bị giảm sút giá trị sử dụng mà '
                                                 'không do lỗi của bên thuê thì bên thuê có quyền yêu cầu '
                                                 'bên cho thuê thực hiện một hoặc một số biện pháp sau đây:\n'
                                                 'a) Sửa chữa tài sản;\n'
                                                 'b)',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-477'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 478,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định '
                                                 'cho bên thuê.\n'
                                                 '2. Trường hợp có tranh chấp về quyền sở hữu đối với tài '
                                                 'sản thuê mà bên thuê không được sử dụng tài sản ổn định '
                                                 'thì bên thuê có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng và yêu cầu bồi thường thiệt hại.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478'}],
  'keywords': ['nghĩa vụ của bên cho thuê',
               'bảo đảm giá trị sử dụng',
               'sửa chữa hư hỏng',
               'Điều 476',
               'Điều 477',
               'Điều 478 BLDS'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art476',
                         'housing_91_2015_qh13_art477',
                         'housing_91_2015_qh13_art478'],
  'expected_answer_points': ['Giao đúng thỏa thuận và thông tin sử dụng.',
                             'Bảo đảm giá trị sử dụng/sửa chữa trừ hư hỏng nhỏ theo tập quán.',
                             'Bảo đảm sử dụng ổn định và hệ quả có điều kiện tại khoản 2 Điều 478.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ nghĩa vụ điện/nước và thông báo thế chấp không nằm nguồn; giữ ba '
                                   'nghĩa vụ tài sản thuê. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_006',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Người đi thuê nhà trọ được pháp luật bảo đảm những quyền lợi cơ bản nào theo quy định của '
              'Luật Nhà ở 2023 và Bộ luật Dân sự 2015?',
  'ground_truth_answer': 'Theo Điều 476 Bộ luật Dân sự 2015, bên thuê được nhận tài sản đúng thỏa thuận; '
                         'Điều 477 cho yêu cầu sửa chữa, giảm giá hoặc các biện pháp có điều kiện. Khoản 3 '
                         'Điều 477 cho tự sửa với chi phí hợp lý khi đã báo mà bên cho thuê không sửa/kịp '
                         'sửa, nhưng phải báo và có quyền yêu cầu thanh toán; không tự suy quyền khấu trừ '
                         'trực tiếp mọi khoản. Điều 478 bảo đảm sử dụng ổn định. Khoản 2 Điều 173 Luật Nhà ở '
                         '2023 bảo vệ quyền tiếp tục thuê khi chuyển chủ, trừ thỏa thuận khác; khoản 3, 4 '
                         'Điều 172 quy định căn cứ và báo trước khi bên thuê đơn phương chấm dứt. Tiền đặt '
                         'cọc xử lý theo khoản 2 Điều 328, tùy việc thực hiện hợp đồng và thỏa thuận.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 476,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải giao tài sản cho bên thuê đúng số '
                                                 'lượng, chất lượng, chủng loại, tình trạng, thời điểm, địa '
                                                 'điểm đã thoả thuận và cung cấp thông tin cần thiết về việc '
                                                 'sử dụng tài sản đó.\n'
                                                 '2. Trường hợp bên cho thuê chậm giao tài sản thì bên thuê '
                                                 'có thể gia hạn giao tài sản hoặc hủy bỏ hợp đồng và yêu '
                                                 'cầu bồi thường thiệt hại; nếu tài sản thuê không đúng chất '
                                                 'lượng như thoả thuận thì bên thuê có quyền yêu cầu bên cho '
                                                 'thuê sửa chữa, giảm giá',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-476'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 477,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng '
                                                 'như đã thoả thuận, phù hợp với mục đích thuê trong suốt '
                                                 'thời gian cho thuê; phải sửa chữa những hư hỏng, khuyết '
                                                 'tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên '
                                                 'thuê phải tự sửa chữa.\n'
                                                 '2. Trường hợp tài sản thuê bị giảm sút giá trị sử dụng mà '
                                                 'không do lỗi của bên thuê thì bên thuê có quyền yêu cầu '
                                                 'bên cho thuê thực hiện một hoặc một số biện pháp sau đây:\n'
                                                 'a) Sửa chữa tài sản;\n'
                                                 'b)',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-477'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 478,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định '
                                                 'cho bên thuê.\n'
                                                 '2. Trường hợp có tranh chấp về quyền sở hữu đối với tài '
                                                 'sản thuê mà bên thuê không được sử dụng tài sản ổn định '
                                                 'thì bên thuê có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng và yêu cầu bồi thường thiệt hại.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp hợp đồng được giao kết, thực hiện thì tài sản '
                                                 'đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực '
                                                 'hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao '
                                                 'kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên '
                                                 'nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, '
                                                 'thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản '
                                                 'đặt cọc và một khoản tiền tương đương giá trị tài sản đặt '
                                                 'cọc, trừ trường hợp có thoả thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 173,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp chủ sở hữu nhà ở chuyển quyền sở hữu nhà ở đang '
                                                 'cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì '
                                                 'bên thuê nhà ở được tiếp tục thuê đến hết thời hạn hợp '
                                                 'đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực '
                                                 'hiện hợp đồng thuê nhà ở đã ký kết trước đó, trừ trường '
                                                 'hợp các bên có thỏa thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-173'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở khi thuộc một trong các trường hợp sau '
                                                 'đây:\n'
                                                 'a) Bên cho thuê nhà ở không sửa chữa nhà ở khi có hư hỏng '
                                                 'nặng;\n'
                                                 'b) Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;\n'
                                                 'c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người '
                                                 'thứ ba.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['quyền của người thuê nhà',
               'tiếp tục thuê khi đổi chủ',
               'tự sửa chữa trừ tiền thuê',
               'Điều 172',
               'Điều 173 Luật Nhà ở 2023',
               'Điều 477 BLDS'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art476',
                         'housing_91_2015_qh13_art477',
                         'housing_91_2015_qh13_art478',
                         'housing_91_2015_qh13_art328',
                         'housing_27_2023_qh15_art173',
                         'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Nhận đúng thỏa thuận; bảo đảm giá trị và sử dụng ổn định.',
                             'Tự sửa theo khoản 3 Điều 477 với điều kiện và quyền yêu cầu thanh toán.',
                             'Tiếp tục thuê khi chuyển chủ có ngoại lệ; chấm dứt có căn cứ/báo trước.',
                             'Cọc theo việc thực hiện hợp đồng/thỏa thuận, không luôn hoàn trả vô điều '
                             'kiện.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Không gán tự khấu trừ vào Điều 477 '
                                   'khoản 2; thêm các căn cứ thực sự hỗ trợ. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_007',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Khi thuê nhà ở, bên thuê phải tuân thủ những nghĩa vụ và trách nhiệm pháp lý nào đối với tài '
              'sản thuê và bên cho thuê?',
  'ground_truth_answer': 'Theo Điều 479, 480, 481, 482 Bộ luật Dân sự 2015 và Luật Nhà ở 2023: Bên thuê nhà '
                         'ở có các nghĩa vụ: 1) Sử dụng nhà ở đúng mục đích đã thỏa thuận trong hợp đồng '
                         '(Điều 480); không được tự ý chuyển đổi mục đích sử dụng (như làm kho hóa chất, '
                         'xưởng gia công gây ồn); 2) Trả đủ tiền thuê nhà và tiền dịch vụ (điện, nước, vệ '
                         'sinh) theo đúng kỳ hạn đã thỏa thuận (Điều 481); 3) Giữ gìn, bảo quản tài sản '
                         'thuê, tự sửa chữa các hư hỏng nhỏ theo tập quán (Điều 479); nếu làm mất mát, hư '
                         'hỏng tài sản do lỗi của mình thì phải bồi thường; 4) Không được tự ý sửa chữa, cải '
                         'tạo, cơi nới hoặc đập phá nhà ở nếu không có sự đồng ý của bên cho thuê; 5) Không '
                         'được cho người khác thuê lại nếu không được bên cho thuê đồng ý (Điều 475); 6) Trả '
                         'lại nhà ở đúng tình trạng đã nhận (trừ hao mòn tự nhiên) khi hết hạn hợp đồng thuê '
                         '(Điều 482).',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 475,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 475. Cho thuê lại Bên thuê có quyền cho thuê lại tài '
                                                 'sản mà mình đã thuê, nếu được bên cho thuê đồng ý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-475'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và '
                                                 'sửa chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. '
                                                 'Bên thuê không chịu trách nhiệm về những hao mòn tự nhiên '
                                                 'do sử dụng tài sản thuê.\n'
                                                 '2. Bên thuê có thể tu sửa và làm tăng giá trị tài sản '
                                                 'thuê, nếu được bên cho thuê đồng ý và có quyền yêu cầu bên '
                                                 'cho thuê thanh toán chi phí hợp lý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 480,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải sử dụng tài sản thuê theo đúng công dụng '
                                                 'của tài sản và đúng mục đích đã thoả thuận.\n'
                                                 '2. Trường hợp bên thuê sử dụng tài sản không đúng mục '
                                                 'đích, không đúng công dụng thì bên cho thuê có quyền đơn '
                                                 'phương chấm dứt thực hiện hợp đồng và yêu cầu bồi thường '
                                                 'thiệt hại.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-480'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 481,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải trả đủ tiền thuê đúng thời hạn đã thoả '
                                                 'thuận; nếu không có thoả thuận về thời hạn trả tiền thuê '
                                                 'thì thời hạn trả tiền thuê được xác định theo tập quán nơi '
                                                 'trả tiền; nếu không thể xác định được thời hạn theo tập '
                                                 'quán thì bên thuê phải trả tiền khi trả lại tài sản thuê.\n'
                                                 '2. Trường hợp các bên thoả thuận việc trả tiền thuê theo '
                                                 'kỳ hạn thì bên cho thuê có quyền đơn phương chấm dứt thực '
                                                 'hiện hợp đồng, nếu bên thuê không trả tiền trong',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-481'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 482,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải trả lại tài sản thuê trong tình trạng như '
                                                 'khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình '
                                                 'trạng đã thoả thuận; nếu giá trị của tài sản thuê bị giảm '
                                                 'sút so với tình trạng khi nhận thì bên cho thuê có quyền '
                                                 'yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên.\n'
                                                 '2. Trường hợp tài sản thuê là động sản thì địa điểm trả '
                                                 'lại tài sản thuê là nơi cư trú hoặc trụ sở của bên cho '
                                                 'thuê, trừ trường hợp có thoả thuận khác.\n'
                                                 '3. Trường hợp',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'd',
                             'annex': None,
                             'supporting_quote': 'Bên thuê tự ý đục phá, cơi nới, cải tạo, phá dỡ nhà ở đang '
                                                 'thuê;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['nghĩa vụ của bên thuê',
               'sử dụng đúng mục đích',
               'trả tiền thuê đúng hạn',
               'trả lại tài sản',
               'Điều 479',
               'Điều 480',
               'Điều 481',
               'Điều 482 BLDS'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art475',
                         'housing_91_2015_qh13_art479',
                         'housing_91_2015_qh13_art480',
                         'housing_91_2015_qh13_art481',
                         'housing_91_2015_qh13_art482',
                         'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Sử dụng nhà đúng mục đích đã thỏa thuận theo Điều 480 BLDS.',
                             'Trả tiền thuê đầy đủ, đúng hạn theo Điều 481 BLDS.',
                             'Bảo quản tài sản, bồi thường nếu làm hỏng do lỗi và trả lại tài sản đúng hạn '
                             '(trừ hao mòn tự nhiên) theo Điều 479, 482 BLDS.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không thêm yêu cầu đồng ý bằng văn bản khi Điều 172 chỉ nói đồng ý. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_008',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Chủ nhà (bên cho thuê) được quyền đơn phương chấm dứt hợp đồng thuê nhà ở trước thời hạn khi '
              'bên thuê có những hành vi vi phạm nào theo Luật Nhà ở 2023?',
  'ground_truth_answer': 'Khoản 2 Điều 172 Luật Nhà ở 2023 quy định: cho thuê các loại nhà ở được liệt kê ở '
                         'điểm a không đúng thẩm quyền/đối tượng/điều kiện; bên thuê không trả đủ tiền từ 03 '
                         'tháng trở lên mà không có lý do đã được thỏa thuận trong hợp đồng; dùng sai mục '
                         'đích; tự ý đục phá/cơi nới/cải tạo/phá dỡ; chuyển đổi/cho mượn/cho thuê lại không '
                         'được đồng ý; gây mất trật tự/vệ sinh ảnh hưởng nghiêm trọng đã bị người có thẩm '
                         'quyền được liệt kê lập biên bản đến lần ba mà không khắc phục; trường hợp cải '
                         'tạo/điều chỉnh giá tại khoản 2 Điều 170. Khi thực hiện còn tuân thủ báo trước theo '
                         'khoản 4 Điều 172.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện '
                                                 'hợp đồng thuê nhà ở và thu hồi nhà ở đang cho thuê khi '
                                                 'thuộc một trong các trường hợp sau đây:\n'
                                                 'a) Bên cho thuê nhà ở thuộc tài sản công, nhà ở xã hội, '
                                                 'nhà ở cho lực lượng vũ trang nhân dân, nhà lưu trú công '
                                                 'nhân trong khu công nghiệp cho thuê không đúng thẩm quyền '
                                                 'hoặc không đúng đối tượng hoặc không đủ điều kiện theo quy '
                                                 'định của pháp luật về nhà ở;\n'
                                                 'b) Bên thuê không trả đủ tiền thuê nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['chủ nhà đơn phương chấm dứt',
               'chậm trả tiền 3 tháng',
               'sử dụng sai mục đích',
               'tự ý cải tạo',
               'cho thuê lại trái phép',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Đủ các điểm a–g khoản 2 Điều 172.',
                             'Nợ từ 03 tháng và không có lý do đã thỏa thuận trong hợp đồng.',
                             'Biên bản lần ba ở điểm e và trường hợp khoản 2 Điều 170.',
                             'Báo trước theo khoản 4.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Viết lại đủ trường hợp khoản 2 Điều 172 '
                                   'và đúng lý do đã thỏa thuận, không phải lý do chính đáng. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_009',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Bên thuê nhà ở có quyền đơn phương chấm dứt khi bên cho thuê vi phạm trong những trường hợp '
              'nào theo khoản 3 Điều 172 Luật Nhà ở 2023?',
  'ground_truth_answer': 'Khoản 3 Điều 172 Luật Nhà ở 2023 nêu: bên cho thuê không sửa chữa nhà ở khi có hư '
                         'hỏng nặng; tăng giá bất hợp lý hoặc tăng mà không báo trước theo thỏa thuận trong '
                         'hợp đồng; quyền sử dụng bị hạn chế do lợi ích của người thứ ba. Khi thực hiện đơn '
                         'phương chấm dứt còn phải đối chiếu khoản 4 về hình thức và thời hạn báo trước, trừ '
                         'thỏa thuận khác.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở khi thuộc một trong các trường hợp sau '
                                                 'đây:\n'
                                                 'a) Bên cho thuê nhà ở không sửa chữa nhà ở khi có hư hỏng '
                                                 'nặng;\n'
                                                 'b) Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;\n'
                                                 'c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người '
                                                 'thứ ba.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['người thuê đơn phương chấm dứt',
               'chủ nhà không sửa nhà hư hỏng nặng',
               'tự ý tăng giá nhà bất hợp lý',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Không sửa hư hỏng nặng; tăng giá bất hợp lý/không báo đúng thỏa thuận; sử dụng '
                             'bị hạn chế do lợi ích người thứ ba.',
                             'Căn cứ khoản 3 Điều 172, còn phải đối chiếu báo trước khoản 4.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Phân biệt hủy bỏ với đơn phương; điều '
                                   'kiện hư hỏng nặng không thêm đe dọa an toàn. Rubric không tự mở rộng mọi '
                                   'thế chấp/tranh chấp đều hạn chế sử dụng. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_010',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Thời hạn thông báo trước bắt buộc khi một bên đơn phương chấm dứt hợp đồng thuê nhà ở là bao '
              'nhiêu ngày theo Luật Nhà ở 2023?',
  'ground_truth_answer': 'Theo khoản 4 Điều 172 Luật Nhà ở 2023: Bên đơn phương chấm dứt thực hiện hợp đồng '
                         'thuê nhà ở phải thông báo bằng văn bản hoặc hình thức khác theo thỏa thuận cho bên '
                         'kia biết trước ít nhất 30 ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                         'hợp vi phạm quy định về thời hạn thông báo mà gây thiệt hại thì phải bồi thường '
                         'theo quy định của pháp luật.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['thời hạn báo trước đơn phương chấm dứt',
               'ít nhất 30 ngày',
               'khoản 3 Điều 172 Luật Nhà ở 2023',
               'bồi thường thiệt hại'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Thời hạn báo trước bắt buộc là ít nhất 30 ngày (trừ trường hợp hai bên có thỏa '
                             'thuận khác).',
                             'Hình thức thông báo: bằng văn bản hoặc hình thức khác do hai bên thỏa thuận.',
                             'Nếu vi phạm thời hạn báo trước mà gây thiệt hại thì bên vi phạm phải bồi '
                             'thường thiệt hại.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Sửa khoản 3 thành khoản 4 Điều 172 '
                                   'trong đáp án. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_011',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Theo khoản 2 Điều 171 Luật Nhà ở 2023, hợp đồng thuê nhà ở không thuộc tài sản công chấm dứt '
              'trong những trường hợp nào?',
  'ground_truth_answer': 'Khoản 2 Điều 171 nêu: hết thời hạn; nếu không xác định hạn thì chấm dứt sau 90 '
                         'ngày từ khi bên cho thuê thông báo; hai bên thỏa thuận; nhà không còn; bên thuê cá '
                         'nhân chết hoặc bị tuyên mất tích mà không ai đang cùng chung sống; bên thuê tổ '
                         'chức giải thể/phá sản/chấm dứt hoạt động; nhà hư hỏng nặng, có nguy cơ sập hoặc '
                         'thuộc diện thu hồi/giải tỏa/phá dỡ, trưng mua/trưng dụng tại điểm e; trường hợp '
                         'Điều 172. Với điểm e, bên cho thuê báo bằng văn bản ít nhất 30 ngày, trừ bất khả '
                         'kháng hoặc thỏa thuận khác. Nhà thuộc tài sản công có chế độ riêng tại khoản 1.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 171,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Trường hợp thuê nhà ở thuộc tài sản công thì việc chấm '
                                                 'dứt hợp đồng thuê nhà ở được thực hiện khi thuộc một trong '
                                                 'các trường hợp quy định tại khoản 1 Điều 127 của Luật '
                                                 'này.\n'
                                                 '2. Trường hợp thuê nhà ở không thuộc tài sản công thì việc '
                                                 'chấm dứt hợp đồng thuê nhà ở được thực hiện khi thuộc một '
                                                 'trong các trường hợp sau đây:\n'
                                                 'a) Hợp đồng thuê nhà ở hết thời hạn; trường hợp trong hợp '
                                                 'đồng không xác định thời hạn thì hợp đồng chấm dứt sau 90 '
                                                 'ngày, kể',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-171'}],
  'keywords': ['chấm dứt hợp đồng thuê nhà',
               'hết thời hạn thuê',
               'nhà bị hư hỏng sập đổ',
               'Điều 171 Luật Nhà ở 2023',
               'thỏa thuận chấm dứt'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art171'],
  'expected_answer_points': ['Đúng phạm vi nhà không thuộc tài sản công.',
                             'Các điểm a–g khoản 2 và 90 ngày nếu hợp đồng không xác định hạn.',
                             'Điểm e báo 30 ngày với ngoại lệ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Nêu đúng nhà không thuộc tài sản công, đủ trường hợp và 90 ngày hợp đồng '
                                   'không xác định hạn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_012',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Quy định pháp luật về giá thuê nhà ở và điều kiện để điều chỉnh giá thuê nhà trong thời hạn '
              'hợp đồng như thế nào?',
  'ground_truth_answer': 'Theo Điều 473 Bộ luật Dân sự 2015 và khoản 1 Điều 170 Luật Nhà ở 2023, giá thuê do '
                         'thỏa thuận, trường hợp Nhà nước quy định giá thì phải tuân theo. Không thể chỉ '
                         'viện lạm phát để tự thay giá đã thỏa thuận. Khoản 2 Điều 170 còn có trường hợp cải '
                         'tạo được bên thuê đồng ý và thời hạn còn lại từ một phần ba thời hạn hợp đồng trở '
                         'xuống: giá mới do thỏa thuận; nếu không thỏa thuận được bên cho thuê có quyền đơn '
                         'phương chấm dứt và phải bồi thường theo pháp luật. Vì vậy không được nói chỉ khi '
                         'hợp đồng sẵn có điều khoản tăng giá mới có mọi khả năng điều chỉnh.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 473,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Giá thuê do các bên thoả thuận hoặc do người thứ ba xác '
                                                 'định theo yêu cầu của các bên, trừ trường hợp luật có quy '
                                                 'định khác.\n'
                                                 '2. Trường hợp không có thỏa thuận hoặc thỏa thuận không rõ '
                                                 'ràng thì giá thuê được xác định theo giá thị trường tại '
                                                 'địa điểm và thời điểm giao kết hợp đồng thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-473'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê và bên thuê nhà ở được thỏa thuận về thời '
                                                 'hạn thuê, giá thuê và hình thức trả tiền thuê nhà ở theo '
                                                 'định kỳ hoặc trả một lần; trường hợp Nhà nước có quy định '
                                                 'về giá thuê nhà ở thì các bên phải thực hiện theo quy định '
                                                 'đó.\n'
                                                 '2. Trường hợp bên cho thuê thực hiện cải tạo nhà ở và được '
                                                 'bên thuê đồng ý thì bên cho thuê được quyền điều chỉnh giá '
                                                 'thuê nhà ở nếu thời gian cho thuê còn lại từ một phần ba '
                                                 'thời hạn của hợp đồng thuê nhà ở trở',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'}],
  'keywords': ['giá thuê nhà ở',
               'thỏa thuận giá thuê',
               'điều chỉnh giá thuê',
               'Điều 473 BLDS 2015',
               'Điều 170 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art473', 'housing_27_2023_qh15_art170'],
  'expected_answer_points': ['Giá thuê do thỏa thuận, có ngoại lệ giá Nhà nước.',
                             'Không tự tăng đơn thuần vì lạm phát.',
                             'Đúng điều kiện cải tạo và giá mới/thỏa thuận/chấm dứt bồi thường tại khoản 2 '
                             'Điều 170.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không bỏ ngoại lệ cải tạo và điều chỉnh giá khoản 2 Điều 170. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_013',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Trách nhiệm sửa chữa nhà ở khi xảy ra hư hỏng, xuống cấp trong thời gian thuê được phân định '
              'giữa bên cho thuê và bên thuê như thế nào?',
  'ground_truth_answer': 'Điều 477 Bộ luật Dân sự 2015 yêu cầu bên cho thuê bảo đảm giá trị sử dụng và sửa '
                         'hư hỏng trừ hư hỏng nhỏ theo tập quán bên thuê phải làm. Khoản 3: đã báo mà bên '
                         'cho thuê không sửa/kịp sửa thì bên thuê được tự sửa với chi phí hợp lý, phải báo '
                         'bên cho thuê và có quyền yêu cầu thanh toán chi phí. Điều 479 yêu cầu bên thuê bảo '
                         'quản, bảo dưỡng, sửa chữa nhỏ; bồi thường nếu làm mất/hư hỏng và không chịu hao '
                         'mòn tự nhiên. Các điều này không tự cho phép khấu trừ bất kỳ chi phí nào vào kỳ '
                         'thuê kế tiếp.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 477,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng '
                                                 'như đã thoả thuận, phù hợp với mục đích thuê trong suốt '
                                                 'thời gian cho thuê; phải sửa chữa những hư hỏng, khuyết '
                                                 'tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên '
                                                 'thuê phải tự sửa chữa.\n'
                                                 '2. Trường hợp tài sản thuê bị giảm sút giá trị sử dụng mà '
                                                 'không do lỗi của bên thuê thì bên thuê có quyền yêu cầu '
                                                 'bên cho thuê thực hiện một hoặc một số biện pháp sau đây:\n'
                                                 'a) Sửa chữa tài sản;\n'
                                                 'b)',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-477'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và '
                                                 'sửa chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. '
                                                 'Bên thuê không chịu trách nhiệm về những hao mòn tự nhiên '
                                                 'do sử dụng tài sản thuê.\n'
                                                 '2. Bên thuê có thể tu sửa và làm tăng giá trị tài sản '
                                                 'thuê, nếu được bên cho thuê đồng ý và có quyền yêu cầu bên '
                                                 'cho thuê thanh toán chi phí hợp lý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'}],
  'keywords': ['trách nhiệm sửa chữa nhà',
               'hư hỏng lớn chủ nhà sửa',
               'sửa chữa nhỏ người thuê',
               'Điều 477',
               'Điều 479 BLDS 2015'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art477', 'housing_91_2015_qh13_art479'],
  'expected_answer_points': ['Bên cho thuê sửa hư hỏng trừ hư hỏng nhỏ theo tập quán.',
                             'Tự sửa: đã báo, chậm/không sửa, chi phí hợp lý, phải báo và yêu cầu thanh '
                             'toán.',
                             'Bên thuê bảo quản/sửa nhỏ/bồi thường có căn cứ, không chịu hao mòn tự nhiên.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Khoản 3 Điều 477 cho yêu cầu thanh toán chi phí hợp lý, không đương '
                                   'nhiên tự trừ tiền thuê. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_014',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Người thuê nhà ở có được quyền cho người khác thuê lại căn nhà hoặc phòng trọ mình đang thuê '
              'không?',
  'ground_truth_answer': 'Điều 475 Bộ luật Dân sự 2015 và khoản 4 Điều 170 Luật Nhà ở 2023 cho thuê lại nếu '
                         'bên cho thuê đồng ý. Tự cho thuê lại không được đồng ý là trường hợp điểm đ khoản '
                         '2 Điều 172 để bên cho thuê đơn phương chấm dứt; phải đối chiếu báo trước ở khoản '
                         '4. Những điều này không tự yêu cầu mọi chấp thuận đều bằng văn bản.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 475,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 475. Cho thuê lại Bên thuê có quyền cho thuê lại tài '
                                                 'sản mà mình đã thuê, nếu được bên cho thuê đồng ý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-475'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê có quyền cho thuê lại nhà ở mà mình đã thuê nếu '
                                                 'được bên cho thuê đồng ý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'đ',
                             'annex': None,
                             'supporting_quote': 'Bên thuê chuyển đổi, cho mượn, cho thuê lại nhà ở đang '
                                                 'thuê mà không có sự đồng ý của bên cho thuê;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['cho thuê lại nhà ở',
               'phải được chủ nhà đồng ý',
               'Điều 475 BLDS 2015',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art475',
                         'housing_27_2023_qh15_art170',
                         'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Cho thuê lại chỉ khi bên cho thuê đồng ý.',
                             'Điểm đ khoản 2 Điều 172 và báo trước khoản 4; không tự đòi hình thức chấp '
                             'thuận chưa có nguồn.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Sửa đúng điểm đ khoản 2 và không thêm '
                                   'hình thức chấp thuận bắt buộc. Rubric đúng điểm đ khoản 2. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_015',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Quyền của bên thuê nhà ở khi chủ sở hữu chuyển quyền sở hữu (bán, tặng cho) nhà ở đang cho '
              'thuê cho người khác được bảo vệ như thế nào?',
  'ground_truth_answer': 'Theo khoản 2 Điều 173 Luật Nhà ở 2023: Trường hợp chủ sở hữu nhà ở chuyển quyền sở '
                         'hữu nhà ở đang cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê '
                         "nhà ở được 'tiếp tục thuê đến hết hạn hợp đồng'. Chủ sở hữu mới có trách nhiệm "
                         'tiếp tục thực hiện hợp đồng thuê nhà ở đã giao kết trước đó với bên thuê, trừ '
                         'trường hợp các bên có thỏa thuận khác.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 173,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp chủ sở hữu nhà ở chuyển quyền sở hữu nhà ở đang '
                                                 'cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì '
                                                 'bên thuê nhà ở được tiếp tục thuê đến hết thời hạn hợp '
                                                 'đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực '
                                                 'hiện hợp đồng thuê nhà ở đã ký kết trước đó, trừ trường '
                                                 'hợp các bên có thỏa thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-173'}],
  'keywords': ['bán nhà đang cho thuê',
               'tiếp tục thuê đến hết hạn',
               'chủ mới tiếp tục hợp đồng',
               'khoản 2 Điều 173 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art173'],
  'expected_answer_points': ['Tiếp tục thuê đến hết hạn khi chuyển chủ theo khoản 2 Điều 173.',
                             'Chủ mới tiếp tục hợp đồng, trừ thỏa thuận khác.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ nghĩa vụ thông báo chuyển chủ không nằm Điều 173. Rubric bảo lưu thỏa '
                                   'thuận khác. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_016',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Theo bảng Quyết định 2699/QĐ-BCT ngày 11/10/2024 trong corpus (snapshot lịch sử), sáu bậc giá '
              'điện sinh hoạt chưa VAT là bao nhiêu đồng/kWh?',
  'ground_truth_answer': 'Biểu giá bán lẻ điện sinh hoạt ban hành kèm theo Quyết định 2699/QĐ-BCT ngày '
                         '11/10/2024 của Bộ Công Thương quy định mức giá bán lẻ điện sinh hoạt 6 bậc thang '
                         '(chưa bao gồm thuế GTGT) như sau: Bậc 1 (từ 0 - 50 kWh): 1.893 đồng/kWh; Bậc 2 (từ '
                         '51 - 100 kWh): 1.956 đồng/kWh; Bậc 3 (từ 101 - 200 kWh): 2.271 đồng/kWh; Bậc 4 (từ '
                         '201 - 300 kWh): 2.860 đồng/kWh; Bậc 5 (từ 301 - 400 kWh): 3.197 đồng/kWh; Bậc 6 '
                         '(từ 401 kWh trở lên): 3.302 đồng/kWh.',
  'ground_truth_articles': [{'law_id': '2699/QĐ-BCT',
                             'article_number': 1,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá bán điện quy định tại Phụ lục kèm theo Quyết định này '
                                                 'chưa bao gồm thuế giá trị gia tăng.',
                             'source_record_id': 'DOC::QD_2699_QD_BCT::ART-1',
                             'record_type': 'article'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 'PL',
                             'clause': None,
                             'point': None,
                             'annex': 'Phụ lục',
                             'supporting_quote': '4.1\tGiá bán lẻ điện sinh hoạt\t\n'
                                                 '\tBậc 1: Cho kWh từ 0 - 50\t1.893\n'
                                                 '\tBậc 2: Cho kWh từ 51 - 100\t1.956\n'
                                                 '\tBậc 3: Cho kWh từ 101 - 200\t2.271\n'
                                                 '\tBậc 4: Cho kWh từ 201 - 300\t2.860\n'
                                                 '\tBậc 5: Cho kWh từ 301 - 400\t3.197\n'
                                                 '\tBậc 6: Cho kWh từ 401 trở lên\t3.302',
                             'record_type': 'annex',
                             'source_record_id': 'QD_2699_QD_BCT::SUPPLEMENT::31'}],
  'keywords': ['biểu giá điện 6 bậc',
               'Quyết định 2699/QĐ-BCT',
               '11/10/2024',
               'Bậc 1 1.893',
               'Bậc 3 2.271',
               'Bậc 6 3.302'],
  'relevant_chunk_ids': ['housing_2699_q_bct_art1',
                         'housing_2699_q_bct_annex_artpl_part1',
                         'housing_2699_q_bct_annex_artpl_part2',
                         'housing_2699_q_bct_annex_artpl_part3'],
  'expected_answer_points': ['0–50 kWh: 1.893; 51–100: 1.956 đồng/kWh.',
                             '101–200: 2.271; 201–300: 2.860 đồng/kWh.',
                             '301–400: 3.197; từ 401: 3.302 đồng/kWh.',
                             'Chưa VAT, bảng lịch sử 11/10/2024.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Khóa bản biểu giá tại 11/10/2024, không mô tả giá tại ngày đánh giá. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_017',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Theo khoản 5 Điều 1 bản gốc Thông tư 25/2018/TT-BCT trong corpus, hợp đồng thuê từ 12 tháng '
              'và có đăng ký tạm trú thì ai ký hợp đồng điện; khi chủ nhà kê khai đủ số người, định mức được '
              'tính ra sao?',
  'ground_truth_answer': 'Bản gốc khoản 5 Điều 1 quy định hợp đồng thuê từ 12 tháng và có tạm trú thì chủ '
                         'nhà trực tiếp ký hoặc đại diện bên thuê ký hợp đồng điện, có cam kết thanh toán '
                         'của chủ nhà. Khi chủ nhà kê khai đủ người, bên bán điện cấp định mức căn cứ '
                         'sổ/chứng từ tạm trú: 4 người = 1 hộ; 1/2/3 người = 1/4, 1/2, 3/4 định mức. Thay '
                         'đổi số người phải thông báo để điều chỉnh. Đây là nội dung bản gốc trong corpus, '
                         'chưa xác minh áp dụng sau các sửa đổi.',
  'ground_truth_articles': [{'law_id': '25/2018/TT-BCT',
                             'article_number': 1,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Sửa đổi Điểm c Khoản 4 Điều 10 như sau:\n'
                                                 '"c) Trường hợp cho sinh viên và người lao động thuê nhà '
                                                 '(bên thuê nhà không phải là một hộ gia đình):\n'
                                                 '- Đối với trường hợp bên thuê nhà có hợp đồng thuê nhà từ '
                                                 '12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực '
                                                 'tiếp ký hợp đồng mua bán điện hoặc đại diện bên thuê nhà '
                                                 'ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện '
                                                 'của chủ nhà);\n'
                                                 '- Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ '
                                                 'nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_25_2018_TT_BCT::ART-1'}],
  'keywords': ['định mức điện',
               'hợp đồng thuê 12 tháng',
               'đăng ký tạm trú',
               '4 người 1 hộ định mức',
               'Thông tư 25/2018/TT-BCT'],
  'relevant_chunk_ids': ['housing_25_2018_tt_bct_art1_part3'],
  'expected_answer_points': ['Từ 12 tháng và tạm trú: chủ nhà/đại diện bên thuê ký, có cam kết thanh toán.',
                             'Kê khai đủ người và chứng từ tạm trú: 4 người/hộ, tỷ lệ lẻ 1/4, 1/2, 3/4.',
                             'Thông báo khi số người thay đổi; chỉ bản gốc khoản 5 Điều 1 trong corpus.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Tách ký hợp đồng '
                                   'dài hạn với cấp định mức khi kê khai đủ, bản gốc 2018. Rubric phân biệt '
                                   'hợp đồng điện với định mức kê khai. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_018',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Trong bản gốc Thông tư 25/2018/TT-BCT thuộc corpus, nếu thời hạn thuê dưới 12 tháng VÀ chủ '
              'nhà không kê khai được đầy đủ số người sử dụng điện, cách áp bậc giá cho toàn bộ sản lượng là '
              'gì?',
  'ground_truth_answer': 'Khoản 5 Điều 1 bản gốc quy định đồng thời hai điều kiện thuê dưới 12 tháng và '
                         'không kê khai đầy đủ số người thì áp giá sinh hoạt bậc 3 (101–200 kWh) cho toàn bộ '
                         'sản lượng tại công tơ. Nếu kê khai đầy đủ thì nguồn còn có cơ chế định mức; không '
                         'được thay chữ và bằng hoặc để áp bậc 3 cho mọi hợp đồng dưới 12 tháng. Đây là đọc '
                         'bản gốc, chưa xác minh lịch sử sửa đổi để áp cho thời điểm khác.',
  'ground_truth_articles': [{'law_id': '25/2018/TT-BCT',
                             'article_number': 1,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Sửa đổi Điểm c Khoản 4 Điều 10 như sau:\n'
                                                 '"c) Trường hợp cho sinh viên và người lao động thuê nhà '
                                                 '(bên thuê nhà không phải là một hộ gia đình):\n'
                                                 '- Đối với trường hợp bên thuê nhà có hợp đồng thuê nhà từ '
                                                 '12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực '
                                                 'tiếp ký hợp đồng mua bán điện hoặc đại diện bên thuê nhà '
                                                 'ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện '
                                                 'của chủ nhà);\n'
                                                 '- Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ '
                                                 'nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_25_2018_TT_BCT::ART-1'}],
  'keywords': ['thuê nhà dưới 12 tháng',
               'không kê khai đủ người',
               'áp giá điện bậc 3',
               'Thông tư 25/2018/TT-BCT'],
  'relevant_chunk_ids': ['housing_25_2018_tt_bct_art1_part3'],
  'expected_answer_points': ['Hai điều kiện đồng thời: dưới 12 tháng VÀ không kê khai đủ.',
                             'Bậc 3 cho toàn bộ công tơ theo bản gốc.',
                             'Kê khai đủ có cơ chế khác; không suy áp mọi thời điểm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Đổi hoặc thành và; '
                                   'không thêm điều cấm thu chênh lệch không nằm khoản trích. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_019',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Trong snapshot bảng Quyết định 2699/QĐ-BCT ngày 11/10/2024, bậc 3 (101–200 kWh) có giá chưa '
              'VAT bao nhiêu đồng/kWh?',
  'ground_truth_answer': 'Theo Quyết định 2699/QĐ-BCT ngày 11/10/2024 của Bộ Công Thương, mức giá bán lẻ '
                         'điện sinh hoạt của Bậc 3 (áp dụng cho lượng điện tiêu thụ từ 101 đến 200 kWh) là '
                         '2.271 đồng/kWh (mức giá này chưa bao gồm thuế giá trị gia tăng).',
  'ground_truth_articles': [{'law_id': '2699/QĐ-BCT',
                             'article_number': 1,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá bán điện quy định tại Phụ lục kèm theo Quyết định này '
                                                 'chưa bao gồm thuế giá trị gia tăng.',
                             'source_record_id': 'DOC::QD_2699_QD_BCT::ART-1',
                             'record_type': 'article'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 'PL',
                             'clause': None,
                             'point': None,
                             'annex': 'Phụ lục',
                             'supporting_quote': '4.1\tGiá bán lẻ điện sinh hoạt\t\n'
                                                 '\tBậc 1: Cho kWh từ 0 - 50\t1.893\n'
                                                 '\tBậc 2: Cho kWh từ 51 - 100\t1.956\n'
                                                 '\tBậc 3: Cho kWh từ 101 - 200\t2.271\n'
                                                 '\tBậc 4: Cho kWh từ 201 - 300\t2.860\n'
                                                 '\tBậc 5: Cho kWh từ 301 - 400\t3.197\n'
                                                 '\tBậc 6: Cho kWh từ 401 trở lên\t3.302',
                             'record_type': 'annex',
                             'source_record_id': 'QD_2699_QD_BCT::SUPPLEMENT::31'}],
  'keywords': ['giá điện bậc 3', '2.271 đồng/kWh', 'Quyết định 2699/QĐ-BCT', 'chưa bao gồm VAT'],
  'relevant_chunk_ids': ['housing_2699_q_bct_art1',
                         'housing_2699_q_bct_annex_artpl_part1',
                         'housing_2699_q_bct_annex_artpl_part2',
                         'housing_2699_q_bct_annex_artpl_part3'],
  'expected_answer_points': ['Mức giá bán lẻ điện sinh hoạt Bậc 3 là 2.271 đồng/kWh.',
                             'Mức giá này chưa bao gồm thuế GTGT.',
                             'Căn cứ Quyết định 2699/QĐ-BCT áp dụng từ ngày 11/10/2024.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Giữ số liệu có corpus, ghi snapshot lịch sử. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_020',
  'domain': 'thue_tro',
  'question_type': 'direct',
  'question': 'Nghĩa vụ hoàn trả tiền đặt cọc khi hợp đồng thuê nhà ở kết thúc đúng hạn mà không có vi phạm '
              'hợp đồng được quy định như thế nào?',
  'ground_truth_answer': 'Khoản 2 Điều 328 Bộ luật Dân sự 2015 quy định khi hợp đồng được giao kết, thực '
                         'hiện thì tài sản cọc được trả lại hoặc trừ để thực hiện nghĩa vụ trả tiền. Nếu hợp '
                         'đồng hoàn tất, không còn nghĩa vụ cần thanh toán và không có thỏa thuận khác hợp '
                         'pháp làm thay đổi xử lý cọc, phải hoàn trả. Khoản 1 Điều 482 và khoản 1 Điều 479 '
                         'loại trừ hao mòn tự nhiên khỏi trách nhiệm bồi thường; không lấy riêng hao mòn tự '
                         'nhiên làm thiệt hại để giữ cọc.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp hợp đồng được giao kết, thực hiện thì tài sản '
                                                 'đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực '
                                                 'hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao '
                                                 'kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên '
                                                 'nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, '
                                                 'thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản '
                                                 'đặt cọc và một khoản tiền tương đương giá trị tài sản đặt '
                                                 'cọc, trừ trường hợp có thoả thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 482,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả lại tài sản thuê trong tình trạng như '
                                                 'khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình '
                                                 'trạng đã thoả thuận; nếu giá trị của tài sản thuê bị giảm '
                                                 'sút so với tình trạng khi nhận thì bên cho thuê có quyền '
                                                 'yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa '
                                                 'chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. Bên '
                                                 'thuê không chịu trách nhiệm về những hao mòn tự nhiên do '
                                                 'sử dụng tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'}],
  'keywords': ['hoàn trả tiền đặt cọc',
               'kết thúc hợp đồng thuê',
               'khoản 2 Điều 328 BLDS',
               'hao mòn tự nhiên',
               'Điều 482'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art328',
                         'housing_91_2015_qh13_art482',
                         'housing_91_2015_qh13_art479'],
  'expected_answer_points': ['Hoàn/trừ cọc theo khoản 2 Điều 328, tùy nghĩa vụ và thỏa thuận.',
                             'Hoàn toàn bộ nếu không còn nghĩa vụ và không có thỏa thuận khác tương ứng.',
                             'Không bồi thường hao mòn tự nhiên theo Điều 479/482.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không quên phương án cọc trừ nghĩa vụ trả tiền và thỏa thuận. Rubric '
                                   'không khẳng định luôn phải hoàn toàn bộ không xét thỏa thuận. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_021',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Chị Mai thuê phòng trọ có hợp đồng thời hạn 1 năm, đã đặt cọc 3 triệu đồng. Sau khi hết hạn '
              'hợp đồng 1 năm, chị Mai dọn dẹp sạch sẽ và bàn giao lại phòng đúng hạn, không làm hư hỏng đồ '
              'đạc, đã trả đủ mọi khoản và không có thỏa thuận chi phí sơn lại hoặc khấu trừ cọc khác. Tuy '
              "nhiên, chủ nhà trọ viện cớ 'sơn tường phòng bị cũ đi theo thời gian' nên tuyên bố trừ toàn bộ "
              '3 triệu đồng tiền cọc của chị Mai để sơn lại phòng. Cách xử lý của chủ nhà có đúng pháp luật '
              'không?',
  'ground_truth_answer': 'Không có căn cứ giữ toàn bộ cọc chỉ vì hao mòn tự nhiên. Khoản 1 Điều 479 và khoản '
                         '1 Điều 482 Bộ luật Dân sự 2015 loại trừ hao mòn tự nhiên khỏi trách nhiệm bồi '
                         'thường và nghĩa vụ trả tài sản như lúc nhận. Đề bài xác định sơn chỉ cũ tự nhiên, '
                         'mọi nghĩa vụ đã hoàn tất và không có thỏa thuận khác. Theo khoản 2 Điều 328, chủ '
                         'nhà phải hoàn trả 3 triệu cọc; không tự gán thêm chế tài hình sự/tố tụng.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa '
                                                 'chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. Bên '
                                                 'thuê không chịu trách nhiệm về những hao mòn tự nhiên do '
                                                 'sử dụng tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 482,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả lại tài sản thuê trong tình trạng như '
                                                 'khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình '
                                                 'trạng đã thoả thuận; nếu giá trị của tài sản thuê bị giảm '
                                                 'sút so với tình trạng khi nhận thì bên cho thuê có quyền '
                                                 'yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp hợp đồng được giao kết, thực hiện thì tài sản '
                                                 'đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực '
                                                 'hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao '
                                                 'kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên '
                                                 'nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, '
                                                 'thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản '
                                                 'đặt cọc và một khoản tiền tương đương giá trị tài sản đặt '
                                                 'cọc, trừ trường hợp có thoả thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'}],
  'keywords': ['trừ cọc tiền sơn tường',
               'hao mòn tự nhiên',
               'trả lại tiền cọc',
               'Điều 328',
               'Điều 477',
               'Điều 482 BLDS'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art479',
                         'housing_91_2015_qh13_art482',
                         'housing_91_2015_qh13_art328'],
  'expected_answer_points': ['Sơn cũ tự nhiên không phải thiệt hại bên thuê phải bồi thường.',
                             'Mọi khoản đã thanh toán, không có thỏa thuận khác.',
                             'Trả 3 triệu theo khoản 2 Điều 328.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Đủ dữ kiện hết nghĩa vụ/thỏa thuận cọc; bỏ gán chiếm giữ trái phép và '
                                   'thủ tục tố tụng. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_022',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Chủ nhà thông báo tiền điện tăng lên 4.500 đồng/kWh và ai không đồng ý phải rời đi trong 3 '
              'ngày. Hợp đồng thuê còn hạn và không có thỏa thuận khác về báo trước. Theo khoản 1, 2, 4 Điều '
              '172 Luật Nhà ở 2023, có thể chỉ dùng yêu cầu này để chấm dứt không; bảng giá lịch sử '
              '11/10/2024 có tự đủ chứng minh hóa đơn điện ở mọi thời điểm không?',
  'ground_truth_answer': 'Khoản 1 Điều 172 không cho bên cho thuê tự chấm dứt trong hạn ngoài trường hợp '
                         'khoản 2; đề bài chưa cho một căn cứ ở khoản 2. Khoản 4 yêu cầu báo trước ít nhất '
                         '30 ngày trừ thỏa thuận khác, nên yêu cầu 3 ngày không đáp ứng dữ kiện hợp đồng đã '
                         'cho. Bảng Quyết định 2699 ngày 11/10/2024 là căn cứ giá lịch sử chưa VAT; tự nó '
                         'chưa đủ thẩm định hóa đơn thiếu kỳ tính, điều kiện mua điện, định mức và căn cứ '
                         'sửa đổi/chuyển tiếp. Không lấy bảng đó để tuyên mọi hóa đơn 4.500 đồng ở mọi thời '
                         'điểm đều trái pháp luật.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hạn thuê nhà ở theo thỏa thuận trong hợp đồng, '
                                                 'bên cho thuê không được đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở và thu hồi nhà ở đang cho thuê, trừ trường '
                                                 'hợp quy định tại khoản 2 Điều này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện '
                                                 'hợp đồng thuê nhà ở và thu hồi nhà ở đang cho thuê khi '
                                                 'thuộc một trong các trường hợp sau đây:\n'
                                                 'a) Bên cho thuê nhà ở thuộc tài sản công, nhà ở xã hội, '
                                                 'nhà ở cho lực lượng vũ trang nhân dân, nhà lưu trú công '
                                                 'nhân trong khu công nghiệp cho thuê không đúng thẩm quyền '
                                                 'hoặc không đúng đối tượng hoặc không đủ điều kiện theo quy '
                                                 'định của pháp luật về nhà ở;\n'
                                                 'b) Bên thuê không trả đủ tiền thuê nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 1,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá bán điện quy định tại Phụ lục kèm theo Quyết định này '
                                                 'chưa bao gồm thuế giá trị gia tăng.',
                             'source_record_id': 'DOC::QD_2699_QD_BCT::ART-1',
                             'record_type': 'article'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 'PL',
                             'clause': None,
                             'point': None,
                             'annex': 'Phụ lục',
                             'supporting_quote': '4.1\tGiá bán lẻ điện sinh hoạt\t\n'
                                                 '\tBậc 1: Cho kWh từ 0 - 50\t1.893\n'
                                                 '\tBậc 2: Cho kWh từ 51 - 100\t1.956\n'
                                                 '\tBậc 3: Cho kWh từ 101 - 200\t2.271\n'
                                                 '\tBậc 4: Cho kWh từ 201 - 300\t2.860\n'
                                                 '\tBậc 5: Cho kWh từ 301 - 400\t3.197\n'
                                                 '\tBậc 6: Cho kWh từ 401 trở lên\t3.302',
                             'record_type': 'annex',
                             'source_record_id': 'QD_2699_QD_BCT::SUPPLEMENT::31'}],
  'keywords': ['tăng giá điện 4.500 đồng',
               'đuổi đi trong 3 ngày',
               'báo trước ít nhất 30 ngày',
               'Thông tư 25/2018',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172',
                         'housing_2699_q_bct_art1',
                         'housing_2699_q_bct_annex_artpl_part1',
                         'housing_2699_q_bct_annex_artpl_part2',
                         'housing_2699_q_bct_annex_artpl_part3'],
  'expected_answer_points': ['Thiếu căn cứ chấm dứt ở khoản 2 Điều 172.',
                             '3 ngày không đáp ứng ít nhất 30 ngày với giả định không thỏa thuận khác.',
                             'Bảng điện lịch sử không tự chứng minh hóa đơn ở thời điểm/điều kiện chưa '
                             'biết.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Sửa kết cấu Điều '
                                   '172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo '
                                   'trước khoản 4. Không đủ lịch sử áp dụng điện để kết luận dứt khoát; giữ '
                                   'tình huống hai vấn đề dưới dạng kiểm tra giới hạn. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_023',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Anh Tuấn đang thuê căn hộ chung cư mini với hợp đồng 1 năm (còn 6 tháng nữa mới hết hạn). Do '
              'có khách khác ngỏ ý trả giá thuê cao hơn 1 triệu đồng/tháng, chủ nhà yêu cầu anh Tuấn phải '
              'chuyển đi sau 3 ngày và hứa trả lại tiền cọc. Anh Tuấn không đồng ý thì bị chủ nhà khóa cửa '
              'bên ngoài. Hợp đồng không có thỏa thuận khác về thời hạn báo trước. Chỉ xét quan hệ thuê nhà, '
              'các hành vi này phù hợp Điều 172 Luật Nhà ở 2023 và Điều 478 BLDS 2015 không?',
  'ground_truth_answer': 'Không phù hợp các căn cứ dân sự được hỏi. Khoản 1, 2 Điều 172 Luật Nhà ở 2023 '
                         'không cho thu hồi trong hạn chỉ vì có người trả cao hơn; khoản 4 yêu cầu báo trước '
                         'ít nhất 30 ngày trừ thỏa thuận khác, nên thông báo 3 ngày không đáp ứng đề bài. '
                         'Khóa cửa cản trở quyền sử dụng ổn định theo khoản 1 Điều 478 BLDS 2015. Các điều '
                         'này chưa đủ kết luận tội phạm, mức bồi thường toàn bộ hoặc thủ tục công an cụ thể.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hạn thuê nhà ở theo thỏa thuận trong hợp đồng, '
                                                 'bên cho thuê không được đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở và thu hồi nhà ở đang cho thuê, trừ trường '
                                                 'hợp quy định tại khoản 2 Điều này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện '
                                                 'hợp đồng thuê nhà ở và thu hồi nhà ở đang cho thuê khi '
                                                 'thuộc một trong các trường hợp sau đây:\n'
                                                 'a) Bên cho thuê nhà ở thuộc tài sản công, nhà ở xã hội, '
                                                 'nhà ở cho lực lượng vũ trang nhân dân, nhà lưu trú công '
                                                 'nhân trong khu công nghiệp cho thuê không đúng thẩm quyền '
                                                 'hoặc không đúng đối tượng hoặc không đủ điều kiện theo quy '
                                                 'định của pháp luật về nhà ở;\n'
                                                 'b) Bên thuê không trả đủ tiền thuê nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 478,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định '
                                                 'cho bên thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478'}],
  'keywords': ['đuổi khách thuê vì giá cao',
               'khóa cửa phòng trọ',
               'xâm phạm chỗ ở',
               'Điều 172 Luật Nhà ở 2023',
               'Điều 478 BLDS'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172', 'housing_91_2015_qh13_art478'],
  'expected_answer_points': ['Khách trả cao hơn không phải căn cứ nêu tại khoản 2.',
                             '3 ngày không đạt hạn báo trước với dữ kiện không thỏa thuận khác.',
                             'Khóa cửa cản trở sử dụng ổn định; không kết tội hình sự.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở '
                                   '2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Bỏ kết '
                                   'tội hình sự/cơ quan can thiệp từ căn cứ dân sự; đủ dữ kiện báo trước. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_024',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Phòng Hương dột nặng, Hương đã thông báo chủ nhà 3 lần nhưng chủ không sửa. Hương tiếp tục '
              'báo sẽ tự sửa mái với chi phí hợp lý 1.500.000 đồng, có hóa đơn. Theo khoản 3 Điều 477 BLDS '
              '2015, Hương có quyền gì về chi phí; khoản này có tự cho phép trừ thẳng vào tiền thuê tháng '
              'sau không?',
  'ground_truth_answer': 'Khoản 3 Điều 477 cho bên thuê tự sửa với chi phí hợp lý khi đã báo mà bên cho thuê '
                         'không sửa hoặc sửa không kịp; phải báo bên cho thuê và có quyền yêu cầu thanh '
                         'toán. Đề bài đã cho thông báo, chi phí hợp lý, hóa đơn nên Hương có quyền yêu cầu '
                         'thanh toán 1.500.000 đồng. Khoản này không tự quy định quyền khấu trừ trực tiếp '
                         'tiền thuê; cần thỏa thuận hoặc căn cứ khác trước khi tự trừ.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 477,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp bên cho thuê đã được thông báo mà không sửa '
                                                 'chữa hoặc sửa chữa không kịp thời thì bên thuê có quyền tự '
                                                 'sửa chữa tài sản thuê với chi phí hợp lý, nhưng phải báo '
                                                 'cho bên cho thuê và có quyền yêu cầu bên cho thuê thanh '
                                                 'toán chi phí sửa chữa.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-477'}],
  'keywords': ['tự sửa mái dột trừ tiền thuê',
               'chủ nhà không sửa chữa',
               'nghĩa vụ bảo đảm giá trị sử dụng',
               'Điều 477 BLDS 2015',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art477'],
  'expected_answer_points': ['Đã báo, không sửa/kịp sửa, chi phí hợp lý, báo việc tự sửa.',
                             'Quyền yêu cầu thanh toán 1.500.000 đồng.',
                             'Không suy tự động quyền khấu trừ trực tiếp.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Tự sửa có thể yêu cầu thanh toán nhưng '
                                   'không tự khấu trừ thuê nếu thiếu căn cứ/thỏa thuận. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_025',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Hợp đồng thuê nhà ở giữa ông Bình và anh Lâm có thời hạn 2 năm với giá thuê cố định là 5 '
              'triệu đồng/tháng, hợp đồng không có bất kỳ điều khoản nào quy định về việc điều chỉnh giá '
              'thuê. Sau 8 tháng, ông Bình thông báo do lạm phát thị trường nên giá thuê sẽ tăng lên 6,5 '
              'triệu đồng/tháng (tăng 30%). Anh Lâm không đồng ý thì ông Bình đe dọa chấm dứt hợp đồng. Ông '
              'Bình có quyền đơn phương tăng giá và chấm dứt hợp đồng không?',
  'ground_truth_answer': 'Với dữ kiện chỉ viện lạm phát và có người thuê không đồng ý, ông Bình không được '
                         'tự thay giá cố định đã thỏa thuận theo Điều 473 BLDS và khoản 1 Điều 170 Luật Nhà '
                         'ở 2023. Khoản 2 Điều 170 có trường hợp cải tạo/điều chỉnh giá riêng, nhưng đề bài '
                         'không có tình tiết đáp ứng. Tăng giá bất hợp lý hoặc không báo theo thỏa thuận là '
                         'căn cứ cho bên thuê tại điểm b khoản 3 Điều 172; không phải quyền chủ nhà chấm dứt '
                         'chỉ vì bị từ chối mức tăng. Việc chấm dứt còn phải có căn cứ và tuân thủ khoản 4 '
                         'Điều 172.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 473,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá thuê do các bên thoả thuận hoặc do người thứ ba xác '
                                                 'định theo yêu cầu của các bên, trừ trường hợp luật có quy '
                                                 'định khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-473'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê và bên thuê nhà ở được thỏa thuận về thời '
                                                 'hạn thuê, giá thuê và hình thức trả tiền thuê nhà ở theo '
                                                 'định kỳ hoặc trả một lần; trường hợp Nhà nước có quy định '
                                                 'về giá thuê nhà ở thì các bên phải thực hiện theo quy định '
                                                 'đó.\n'
                                                 '2. Trường hợp bên cho thuê thực hiện cải tạo nhà ở và được '
                                                 'bên thuê đồng ý thì bên cho thuê được quyền điều chỉnh giá '
                                                 'thuê nhà ở nếu thời gian cho thuê còn lại từ một phần ba '
                                                 'thời hạn của hợp đồng thuê nhà ở trở',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['tự ý tăng giá thuê 30%',
               'hợp đồng 2 năm cố định',
               'không được đơn phương tăng giá',
               'Điều 473 BLDS 2015',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art473',
                         'housing_27_2023_qh15_art170',
                         'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Lạm phát không tự thay giá cố định đã thỏa thuận.',
                             'Đề bài không có điều kiện cải tạo của khoản 2 Điều 170.',
                             'Bên thuê có căn cứ tại điểm b khoản 3 Điều 172; chủ không tự chấm dứt vì từ '
                             'chối tăng giá.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Không bỏ trường hợp cải tạo; sửa khoản '
                                   'về giá và quyền bên thuê. Rubric đúng tình huống và bảo lưu khoản 2 Điều '
                                   '170. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_026',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Chị Thu thuê 1 năm, cọc 4 triệu, sau 6 tháng chuyển công tác và báo trước 30 ngày; hợp đồng '
              'không ghi điều khoản cho phép chấm dứt sớm hoặc xử lý cọc khi chuyển công tác. Theo khoản 3, '
              '4 Điều 172 Luật Nhà ở 2023 và Điều 328 BLDS 2015, riêng việc đã báo đủ 30 ngày có tự bảo đảm '
              'chấm dứt hợp pháp và được hoàn toàn bộ cọc không?',
  'ground_truth_answer': 'Không. Khoản 4 Điều 172 quy định cách và hạn báo trước, không tự tạo căn cứ chấm '
                         'dứt; khoản 3 nêu các trường hợp bên thuê được đơn phương chấm dứt do bên cho thuê, '
                         'không liệt kê riêng việc chuyển công tác. Điều 328 quy định khi thực hiện hợp đồng '
                         'thì trả/trừ cọc, bên đặt cọc từ chối thực hiện có thể mất cọc trừ thỏa thuận khác. '
                         'Vì vậy thiếu điều khoản phạt cọc không đồng nghĩa đương nhiên được hoàn cọc; phải '
                         'xác định căn cứ chấm dứt, phạm vi bảo đảm và thỏa thuận, không chốt chủ nhà chắc '
                         'chắn được giữ hay phải hoàn toàn bộ 4 triệu.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở khi thuộc một trong các trường hợp sau '
                                                 'đây:\n'
                                                 'a) Bên cho thuê nhà ở không sửa chữa nhà ở khi có hư hỏng '
                                                 'nặng;\n'
                                                 'b) Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;\n'
                                                 'c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người '
                                                 'thứ ba.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Đặt cọc là việc một bên (sau đây gọi là bên đặt cọc) '
                                                 'giao cho bên kia (sau đây gọi là bên nhận đặt cọc) một '
                                                 'khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị '
                                                 'khác (sau đây gọi chung là tài sản đặt cọc) trong một thời '
                                                 'hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.\n'
                                                 '2. Trường hợp hợp đồng được giao kết, thực hiện thì tài '
                                                 'sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để '
                                                 'thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'}],
  'keywords': ['chấm dứt trước hạn báo trước 30 ngày',
               'mất tiền cọc',
               'không có điều khoản phạt',
               'Điều 328 BLDS',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172', 'housing_91_2015_qh13_art328'],
  'expected_answer_points': ['Hạn báo trước không phải căn cứ chấm dứt.',
                             'Chuyển công tác không được riêng khoản 3 liệt kê.',
                             'Điều 328 có chế độ cọc mặc định; thiếu điều khoản phạt không bảo đảm hoàn cọc.',
                             'Chưa quyết định số tiền cụ thể được giữ/hoàn.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Báo trước đủ không tự tạo quyền chấm '
                                   'dứt/được hoàn cọc; thu hẹp phân tích pháp lý có thể trả lời. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_027',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Chủ nhà trọ muốn lấy lại phòng để sửa chữa bán nhà nhưng người thuê không chịu dời đi trước '
              'hạn hợp đồng. Chủ nhà liền cắt toàn bộ đường cấp điện và nước sinh hoạt vào phòng trọ để ép '
              'người thuê phải tự bỏ đi. Hành vi cắt điện nước ép người thuê rời đi của chủ nhà có vi phạm '
              'pháp luật không?',
  'ground_truth_answer': 'Cắt điện nước để ép rời đi cản trở việc sử dụng ổn định, không phù hợp khoản 1 '
                         'Điều 478 BLDS 2015. Khoản 1, 2 Điều 172 Luật Nhà ở 2023 không cho thu hồi trong '
                         'hạn chỉ vì muốn bán; khoản 2 Điều 173 còn bảo vệ việc tiếp tục thuê khi chuyển '
                         'chủ, trừ thỏa thuận khác. Không thể từ các căn cứ này tự xác định mức xử phạt hành '
                         'chính hoặc mệnh lệnh cưỡng chế của một cơ quan cụ thể.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 478,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định '
                                                 'cho bên thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trong thời hạn thuê nhà ở theo thỏa thuận trong hợp đồng, '
                                                 'bên cho thuê không được đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở và thu hồi nhà ở đang cho thuê, trừ trường '
                                                 'hợp quy định tại khoản 2 Điều này.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện '
                                                 'hợp đồng thuê nhà ở và thu hồi nhà ở đang cho thuê khi '
                                                 'thuộc một trong các trường hợp sau đây:\n'
                                                 'a) Bên cho thuê nhà ở thuộc tài sản công, nhà ở xã hội, '
                                                 'nhà ở cho lực lượng vũ trang nhân dân, nhà lưu trú công '
                                                 'nhân trong khu công nghiệp cho thuê không đúng thẩm quyền '
                                                 'hoặc không đúng đối tượng hoặc không đủ điều kiện theo quy '
                                                 'định của pháp luật về nhà ở;\n'
                                                 'b) Bên thuê không trả đủ tiền thuê nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 173,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp chủ sở hữu nhà ở chuyển quyền sở hữu nhà ở đang '
                                                 'cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì '
                                                 'bên thuê nhà ở được tiếp tục thuê đến hết thời hạn hợp '
                                                 'đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực '
                                                 'hiện hợp đồng thuê nhà ở đã ký kết trước đó, trừ trường '
                                                 'hợp các bên có thỏa thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-173'}],
  'keywords': ['cắt điện nước phòng trọ',
               'ép người thuê dời đi',
               'Điều 478 BLDS 2015',
               'xâm phạm quyền sử dụng ổn định',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art478',
                         'housing_27_2023_qh15_art172',
                         'housing_27_2023_qh15_art173'],
  'expected_answer_points': ['Cản trở quyền sử dụng ổn định.',
                             'Muốn bán không tự cho thu hồi, quyền tiếp tục thuê có ngoại lệ.',
                             'Không bịa chế tài/cơ quan xử phạt.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Không thêm chế tài hành chính/cơ quan '
                                   'từ nghĩa vụ dân sự. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_028',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Anh Long không trả đủ tiền thuê liên tiếp tháng 9, 10, 11/2024, không có lý do được thỏa '
              'thuận trong hợp đồng. Bà Năm muốn đơn phương chấm dứt; hợp đồng không có thỏa thuận khác về '
              'thời hạn/hình thức báo trước. Theo Điều 172 Luật Nhà ở 2023, bà Năm có căn cứ không và phải '
              'báo thế nào?',
  'ground_truth_answer': 'Có căn cứ tại điểm b khoản 2 Điều 172: không trả đủ tiền theo hợp đồng từ 03 tháng '
                         'trở lên mà không có lý do đã được thỏa thuận. Khoản 4 yêu cầu thông báo bằng văn '
                         'bản hoặc hình thức khác theo thỏa thuận trong hợp đồng, biết trước ít nhất 30 ngày '
                         'trừ thỏa thuận khác. Với dữ kiện không có thỏa thuận khác, bà Năm cần báo bằng văn '
                         'bản ít nhất 30 ngày; căn cứ chấm dứt không cho tự đuổi ngay.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Bên thuê không trả đủ tiền thuê nhà ở theo thỏa thuận '
                                                 'trong hợp đồng từ 03 tháng trở lên mà không có lý do đã '
                                                 'được thỏa thuận trong hợp đồng;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['không trả tiền nhà 3 tháng',
               'đơn phương chấm dứt hợp đồng',
               'báo trước ít nhất 30 ngày',
               'điểm a khoản 1 Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Đủ 03 tháng 9,10,11; không có lý do đã thỏa thuận.',
                             'Điểm b khoản 2 Điều 172.',
                             'Bằng văn bản ít nhất 30 ngày theo dữ kiện, không tự đuổi ngay.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở '
                                   '2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Thống '
                                   'nhất đúng ba tháng; lý do không trả theo thỏa thuận; đủ ngoại lệ báo '
                                   'trước. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_029',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Anh Việt thuê một phòng trọ khép kín rộng 30m2. Sau khi ở được 2 tháng, anh Việt tự ý ngăn '
              'đôi căn phòng bằng vách thạch cao và cho 2 người bạn khác vào ở ghép để thu tiền phòng hàng '
              'tháng mà không hỏi ý kiến hay có sự đồng ý của chủ nhà. Khi chủ nhà phát hiện yêu cầu chấm '
              'dứt hợp đồng, anh Việt cho rằng mình đã trả tiền trọn gói nên có quyền sử dụng tùy ý. Ai đúng '
              'ai sai trong tranh chấp này?',
  'ground_truth_answer': 'Điều 475 BLDS 2015 chỉ cho thuê lại khi bên cho thuê đồng ý. Điểm đ khoản 2 Điều '
                         '172 Luật Nhà ở 2023 cho bên cho thuê đơn phương chấm dứt nếu chuyển đổi/cho '
                         'mượn/cho thuê lại không được đồng ý; tự cải tạo còn thuộc điểm d khi đủ tính chất '
                         'cải tạo. Việc đã trả trọn gói không thay sự đồng ý này. Khi chấm dứt phải tuân thủ '
                         'khoản 4 về báo trước ít nhất 30 ngày, trừ thỏa thuận khác; không từ căn cứ chấm '
                         'dứt tự gán mọi biện pháp tháo dỡ hoặc mức bồi thường.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 475,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 475. Cho thuê lại Bên thuê có quyền cho thuê lại tài '
                                                 'sản mà mình đã thuê, nếu được bên cho thuê đồng ý.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-475'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'd',
                             'annex': None,
                             'supporting_quote': 'Bên thuê tự ý đục phá, cơi nới, cải tạo, phá dỡ nhà ở đang '
                                                 'thuê;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'đ',
                             'annex': None,
                             'supporting_quote': 'Bên thuê chuyển đổi, cho mượn, cho thuê lại nhà ở đang '
                                                 'thuê mà không có sự đồng ý của bên cho thuê;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['tự ý ngăn phòng cho thuê lại',
               'không có sự đồng ý',
               'Điều 475 BLDS 2015',
               'điểm c điểm d khoản 1 Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art475', 'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Không được cho thuê lại nếu chưa đồng ý: Điều 475 và điểm đ khoản 2 Điều 172.',
                             'Tự cải tạo nếu đủ tính chất thuộc điểm d khoản 2 Điều 172.',
                             'Khi chấm dứt tuân khoản 4 báo trước có ngoại lệ; không tự gán biện pháp tháo '
                             'dỡ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở '
                                   '2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Đúng '
                                   'điểm d/đ khoản 2, báo trước có ngoại lệ; bỏ kết luận sai hoàn toàn và '
                                   'biện pháp không dẫn. Rubric không giữ nhầm điểm c/d của Luật cũ. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_030',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Anh Kiên ký hợp đồng thuê nhà nguyên căn thời hạn 3 năm để ở cùng gia đình. Mới ở được 1 năm '
              'thì chủ nhà thông báo đã bán căn nhà cho một người khác và yêu cầu gia đình anh Kiên phải dọn '
              'đi trong vòng 1 tháng để giao nhà cho chủ mới. Các bên không có thỏa thuận khác về tiếp tục '
              'thuê khi chuyển chủ. Gia đình anh Kiên có bắt buộc phải dọn đi không?',
  'ground_truth_answer': 'Gia đình anh Kiên hoàn toàn không bắt buộc phải dọn đi. Căn cứ khoản 2 Điều 173 '
                         "Luật Nhà ở 2023: 'Trường hợp chủ sở hữu chuyển quyền sở hữu nhà ở đang cho thuê "
                         'cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được tiếp tục '
                         'thuê đến hết hạn hợp đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực hiện '
                         'hợp đồng thuê nhà ở đã giao kết trước đó, trừ trường hợp các bên có thỏa thuận '
                         "khác'. Vì hợp đồng của anh Kiên vẫn còn thời hạn 2 năm, anh Kiên có quyền tiếp tục "
                         'sinh sống và thuê căn nhà đến hết thời hạn 3 năm. Người mua nhà mới phải kế thừa '
                         'toàn bộ quyền và nghĩa vụ của chủ nhà cũ và không được quyền ép anh Kiên dọn đi '
                         'trước hạn.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 173,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp chủ sở hữu nhà ở chuyển quyền sở hữu nhà ở đang '
                                                 'cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì '
                                                 'bên thuê nhà ở được tiếp tục thuê đến hết thời hạn hợp '
                                                 'đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực '
                                                 'hiện hợp đồng thuê nhà ở đã ký kết trước đó, trừ trường '
                                                 'hợp các bên có thỏa thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-173'}],
  'keywords': ['chủ nhà bán nhà',
               'tiếp tục thuê 2 năm',
               'chủ mới kế thừa hợp đồng',
               'khoản 2 Điều 173 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art173'],
  'expected_answer_points': ['Gia đình anh Kiên không phải dọn đi.',
                             'Căn cứ khoản 2 Điều 173 Luật Nhà ở 2023: bên thuê được tiếp tục thuê đến hết '
                             'hạn hợp đồng 3 năm.',
                             'Chủ sở hữu mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê đã ký kết trước '
                             'đó.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung giả định không có thỏa thuận khác để kết luận tiếp tục thuê dứt '
                                   'khoát. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_031',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Chủ nhà giữ chìa khóa dự phòng và thường xuyên tự mở phòng chị Thảo khi chị đi vắng dù chị '
              'phản đối, làm gián đoạn sử dụng phòng. Chỉ đối chiếu khoản 1 Điều 478 BLDS 2015, hành vi này '
              'có phù hợp nghĩa vụ bảo đảm quyền sử dụng tài sản ổn định không?',
  'ground_truth_answer': 'Không phù hợp nghĩa vụ bảo đảm quyền sử dụng tài sản ổn định theo khoản 1 Điều 478 '
                         'trong dữ kiện tự vào nhiều lần dù bên thuê phản đối, cản trở sử dụng. Quyền sở hữu '
                         'nhà không loại bỏ nghĩa vụ cho thuê đã cam kết. Căn cứ này chưa đủ xác định một '
                         'tội danh, quyền tự thay khóa hoặc ngoại lệ vào nhà khẩn cấp.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 478,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định '
                                                 'cho bên thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478'}],
  'keywords': ['chủ nhà tự ý mở cửa phòng',
               'xâm phạm chỗ ở riêng tư',
               'quyền sử dụng ổn định',
               'Điều 478 BLDS 2015'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art478'],
  'expected_answer_points': ['Nghĩa vụ bảo đảm sử dụng ổn định theo khoản 1 Điều 478.',
                             'Tự vào gây gián đoạn dù phản đối không phù hợp nghĩa vụ.',
                             'Không thêm tội danh/quyền thay khóa từ căn cứ này.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ Điều 22 BLDS bị nhầm với Hiến pháp và quyền thay khóa/khẩn cấp không '
                                   'có nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_032',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Tuấn làm vỡ gương phòng trọ. Hai bên xác nhận thiệt hại thực tế duy nhất là 400.000 đồng gồm '
              'thay gương cùng loại và lắp đặt; không có thỏa thuận hay quy định khác làm thay đổi trách '
              'nhiệm. Chủ nhà đòi 2.500.000 đồng với danh nghĩa bồi thường chính thiệt hại này. Theo Điều 13 '
              'và khoản 1 Điều 479 BLDS 2015, yêu cầu này có cơ sở không?',
  'ground_truth_answer': 'Khoản 1 Điều 479 yêu cầu bên thuê làm hư hỏng phải bồi thường; Điều 13 quy định '
                         'bồi thường toàn bộ thiệt hại, trừ thỏa thuận khác hoặc luật khác quy định. Với '
                         'thiệt hại duy nhất đã xác nhận 400.000 đồng và không có căn cứ khác, yêu cầu '
                         '2.500.000 đồng vượt thiệt hại 2.100.000 đồng không được các căn cứ này hỗ trợ. '
                         'Không khái quát 400.000 là trần cho trường hợp có thiệt hại khác chưa được đánh '
                         'giá.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 479,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa '
                                                 'chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường. Bên '
                                                 'thuê không chịu trách nhiệm về những hao mòn tự nhiên do '
                                                 'sử dụng tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 13,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 13. Bồi thường thiệt hại Cá nhân, pháp nhân có quyền '
                                                 'dân sự bị xâm phạm được bồi thường toàn bộ thiệt hại, trừ '
                                                 'trường hợp các bên có thỏa thuận khác hoặc luật có quy '
                                                 'định khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-II::ART-13'}],
  'keywords': ['bồi thường vỡ gương phòng trọ',
               'thiệt hại thực tế',
               'Điều 479 BLDS 2015',
               'đòi đền gấp nhiều lần'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art479', 'housing_91_2015_qh13_art13'],
  'expected_answer_points': ['Có nghĩa vụ bồi thường hư hỏng.',
                             'Thiệt hại duy nhất 400.000; yêu cầu thêm 2.100.000 thiếu căn cứ với giả định '
                             'đã cho.',
                             'Bảo lưu thỏa thuận/luật khác và thiệt hại khác trong tình huống khác.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Thiệt hại 400k chỉ đủ chốt khi không có thiệt hại/thỏa thuận khác, thêm '
                                   'nguồn Điều 13. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_033',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Hai bên giao kết hợp đồng thuê căn hộ chung cư mini bằng văn bản viết tay, có đầy đủ chữ ký '
              'của bên cho thuê và bên thuê nhưng không đi công chứng, chứng thực tại UBND hay văn phòng '
              'công chứng. Sau 3 tháng, chủ nhà cho rằng hợp đồng viết tay không công chứng nên vô hiệu và '
              'đuổi người thuê đi. Chỉ riêng việc không công chứng có làm hợp đồng thuê nhà này vô hiệu '
              'không?',
  'ground_truth_answer': 'Không thể coi vô hiệu chỉ vì không công chứng. Điều 163 Luật Nhà ở 2023 yêu cầu '
                         'lập văn bản; khoản 2 Điều 164 quy định thuê nhà không phải công chứng/chứng thực '
                         'trừ nhu cầu của các bên, và thời điểm hiệu lực do thỏa thuận hoặc khi ký nếu không '
                         'có thỏa thuận. Cần phân biệt hình thức này với các điều kiện hiệu lực khác; chữ ký '
                         'và viết tay không tự chứng minh mọi điều kiện còn lại.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 163,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Họ và tên của cá nhân, tên của tổ chức và địa chỉ của '
                                                 'các bên;\n'
                                                 '2. Mô tả đặc điểm của nhà ở giao dịch và đặc điểm của thửa '
                                                 'đất ở gắn với nhà ở đó.\n'
                                                 'Đối với hợp đồng mua bán, hợp đồng thuê mua căn hộ chung '
                                                 'cư thì các bên phải ghi rõ phần sở hữu chung, sử dụng '
                                                 'chung; thời hạn sử dụng nhà chung cư theo hồ sơ thiết kế; '
                                                 'diện tích sử dụng thuộc quyền sở hữu riêng; diện tích sàn '
                                                 'căn hộ; mục đích sử dụng của phần sở hữu chung, sử dụng '
                                                 'chung trong nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-163'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 164,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp tổ chức tặng cho nhà tình nghĩa, nhà tình '
                                                 'thương, nhà đại đoàn kết; mua bán, thuê mua nhà ở thuộc '
                                                 'tài sản công; mua bán, thuê mua nhà ở mà một bên là tổ '
                                                 'chức, bao gồm: nhà ở xã hội, nhà ở cho lực lượng vũ trang '
                                                 'nhân dân, nhà ở phục vụ tái định cư; góp vốn bằng nhà ở mà '
                                                 'có một bên là tổ chức; thuê, mượn, ở nhờ, ủy quyền quản lý '
                                                 'nhà ở thì không phải thực hiện công chứng, chứng thực hợp '
                                                 'đồng, trừ trường hợp các bên có nhu cầu.\n'
                                                 'Đối với',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-164'}],
  'keywords': ['hợp đồng thuê viết tay',
               'không công chứng vẫn có hiệu lực',
               'khoản 2 khoản 3 Điều 164 Luật Nhà ở 2023',
               'Điều 163'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art163', 'housing_27_2023_qh15_art164'],
  'expected_answer_points': ['Không bắt buộc công chứng theo khoản 2 Điều 164.',
                             'Văn bản theo Điều 163, thời điểm hiệu lực ngay khoản 2 Điều 164.',
                             'Không khẳng định mọi điều kiện hiệu lực chỉ từ chữ ký/viết tay.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không công chứng không tự làm vô hiệu, nhưng không bảo đảm mọi điều kiện '
                                   'hiệu lực khác. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_034',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Bạn Cường thỏa thuận thuê một phòng trọ và đặt cọc 2 triệu đồng để giữ phòng, hai bên viết '
              'giấy biên nhận cọc hẹn đúng ngày 01/09 sẽ đến ký hợp đồng và nhận bàn giao phòng. Đúng ngày '
              '01/09, Cường đến nhận phòng thì chủ nhà thông báo đã cho người khác thuê mất từ hôm qua và '
              'chỉ đồng ý trả lại đúng 2 triệu tiền cọc. Hai bên không có thỏa thuận khác về xử lý cọc. Cách '
              'giải quyết của chủ nhà có đúng quy định về đặt cọc không?',
  'ground_truth_answer': 'Cách giải quyết của chủ nhà là không đúng quy định pháp luật về đặt cọc. Căn cứ '
                         "khoản 2 Điều 328 Bộ luật Dân sự 2015: 'Nếu bên nhận đặt cọc từ chối việc giao kết, "
                         'thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền '
                         "tương đương giá trị tài sản đặt cọc, trừ trường hợp có thỏa thuận khác'. Vì chủ "
                         'nhà đã nhận cọc nhưng tự ý cho người khác thuê (từ chối giao kết hợp đồng với '
                         'Cường), chủ nhà đã vi phạm nghĩa vụ đặt cọc. Do đó, ngoài việc phải hoàn trả lại 2 '
                         'triệu tiền cọc ban đầu, chủ nhà còn bắt buộc phải trả thêm cho Cường một khoản '
                         'tiền phạt cọc tương đương 2 triệu đồng nữa (tổng cộng chủ nhà phải trả cho Cường '
                         'là 4 triệu đồng), trừ khi trong giấy đặt cọc hai bên có thỏa thuận khác.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp hợp đồng được giao kết, thực hiện thì tài sản '
                                                 'đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực '
                                                 'hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao '
                                                 'kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên '
                                                 'nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, '
                                                 'thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản '
                                                 'đặt cọc và một khoản tiền tương đương giá trị tài sản đặt '
                                                 'cọc, trừ trường hợp có thoả thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'}],
  'keywords': ['chủ nhà bẻ cọc',
               'phạt cọc gấp đôi',
               'trả cọc và tiền tương đương',
               'khoản 2 Điều 328 BLDS 2015'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art328'],
  'expected_answer_points': ['Cách giải quyết của chủ nhà chỉ trả lại 2 triệu là không đúng luật.',
                             'Căn cứ khoản 2 Điều 328 BLDS 2015: bên nhận cọc từ chối giao kết hợp đồng phải '
                             'trả lại tiền cọc và bồi thường một khoản tiền tương đương giá trị cọc.',
                             'Chủ nhà phải trả cho Cường tổng cộng 4 triệu đồng (trừ khi có thỏa thuận '
                             'khác).'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Đủ giả định không có thỏa thuận cọc khác. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_035',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Hợp đồng thuê phòng trọ thỏa thuận rõ giá thuê là 3 triệu đồng/tháng và tiền nước 100.000 '
              "đồng/người/tháng. Tuy nhiên, sau 2 tháng ở, chủ nhà tự đặt ra thêm một khoản phí mới là 'phí "
              "khấu hao tài sản nhà trọ' 200.000 đồng/tháng/phòng và yêu cầu người thuê phải nộp thêm vào kỳ "
              'trả tiền tới. Người thuê có nghĩa vụ phải đóng khoản phí này không?',
  'ground_truth_answer': 'Theo Điều 473 BLDS 2015 và khoản 1 Điều 170 Luật Nhà ở 2023, giá thuê/hình thức '
                         'trả do các bên thỏa thuận, trừ trường hợp giá Nhà nước quy định. Trong dữ kiện chỉ '
                         'có giá thuê, tiền nước và không có thỏa thuận khoản mới, chủ nhà chưa có căn cứ '
                         'đơn phương bắt trả thêm 200.000 đồng bằng cách đổi tên thành phí khấu hao. Không '
                         'từ đó suy mọi loại chi phí khấu hao đều có một chế độ pháp luật riêng chưa được '
                         'nguồn nêu.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 473,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá thuê do các bên thoả thuận hoặc do người thứ ba xác '
                                                 'định theo yêu cầu của các bên, trừ trường hợp luật có quy '
                                                 'định khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-473'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê và bên thuê nhà ở được thỏa thuận về thời hạn '
                                                 'thuê, giá thuê và hình thức trả tiền thuê nhà ở theo định '
                                                 'kỳ hoặc trả một lần; trường hợp Nhà nước có quy định về '
                                                 'giá thuê nhà ở thì các bên phải thực hiện theo quy định '
                                                 'đó.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'}],
  'keywords': ['tự ý thu phí khấu hao',
               'không có trong hợp đồng',
               'phí ngoài hợp đồng',
               'Điều 473 BLDS 2015',
               'Điều 170 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art473', 'housing_27_2023_qh15_art170'],
  'expected_answer_points': ['Giá thuê theo thỏa thuận và ngoại lệ giá Nhà nước.',
                             'Không có thỏa thuận khoản mới nên yêu cầu thêm chưa có căn cứ.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ người sử dụng lao động và lý giải khấu hao ngoài căn cứ; sửa khoản 1 '
                                   'về giá. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_036',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': "Anh Thành thuê một căn nhà riêng trong ngõ với mục đích ghi trong hợp đồng là 'để ở'. Tuy "
              'nhiên, anh Thành mang hàng tấn hóa chất dễ cháy nổ và bình gas công nghiệp về chứa kín nhà để '
              'sang chiết bán hàng, bị tổ dân phố và hàng xóm nhiều lần phản ánh vì nguy cơ cháy nổ cao. Chủ '
              'nhà phát hiện và yêu cầu chấm dứt hợp đồng ngay lập tức. Quyết định của chủ nhà có đúng luật '
              'không?',
  'ground_truth_answer': 'Sử dụng nhà thuê để ở làm nơi chứa/sang chiết hóa chất trái mục đích thỏa thuận là '
                         'căn cứ đơn phương chấm dứt tại điểm c khoản 2 Điều 172 Luật Nhà ở 2023 và khoản 2 '
                         'Điều 480 BLDS 2015. Tuy nhiên quyền chấm dứt phải phân biệt thời hạn thực hiện: '
                         'khoản 4 Điều 172 yêu cầu báo trước ít nhất 30 ngày, trừ thỏa thuận khác. Đề bài '
                         'chưa có thỏa thuận cho chấm dứt ngay nên không thể kết luận yêu cầu ngay lập tức '
                         'đã đúng toàn bộ. Không tự gán chế tài PCCC từ hai căn cứ thuê nhà này.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 2,
                             'point': 'c',
                             'annex': None,
                             'supporting_quote': 'Bên thuê sử dụng nhà ở không đúng mục đích đã thỏa thuận '
                                                 'trong hợp đồng;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 480,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên thuê phải sử dụng tài sản thuê theo đúng công dụng '
                                                 'của tài sản và đúng mục đích đã thoả thuận.\n'
                                                 '2. Trường hợp bên thuê sử dụng tài sản không đúng mục '
                                                 'đích, không đúng công dụng thì bên cho thuê có quyền đơn '
                                                 'phương chấm dứt thực hiện hợp đồng và yêu cầu bồi thường '
                                                 'thiệt hại.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-480'}],
  'keywords': ['chứa hóa chất cháy nổ',
               'sử dụng sai mục đích',
               'chấm dứt hợp đồng',
               'điểm b khoản 1 Điều 172 Luật Nhà ở 2023',
               'Điều 480 BLDS'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172', 'housing_91_2015_qh13_art480'],
  'expected_answer_points': ['Có căn cứ do dùng sai mục đích.',
                             'Căn cứ không thay báo trước ít nhất 30 ngày trừ thỏa thuận khác.',
                             'Chưa đủ căn cứ xác nhận ngay lập tức hoặc chế tài PCCC.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Căn cứ dùng sai mục đích không tự cho '
                                   'chấm dứt ngay, đúng điểm c khoản 2. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_037',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Trong bài đọc bản gốc Thông tư 25/2018/TT-BCT thuộc corpus, nhóm 4 sinh viên thuê 1 năm, có '
              'chứng từ tạm trú và chủ nhà kê khai đầy đủ số người. Chủ nhà nói phải là nhà riêng có sổ đỏ '
              'mới được cấp định mức điện. Khoản 5 Điều 1 bản gốc có đặt điều kiện sổ đỏ đó không và định '
              'mức được tính thế nào?',
  'ground_truth_answer': 'Khoản 5 Điều 1 bản gốc không đặt điều kiện sổ đỏ cho cơ chế được hỏi. Khi kê khai '
                         'đủ và có căn cứ tạm trú, 4 người được tính là 1 hộ định mức. Với hợp đồng từ 12 '
                         'tháng và tạm trú, chủ nhà trực tiếp ký hoặc đại diện bên thuê ký hợp đồng điện, có '
                         'cam kết thanh toán của chủ nhà. Kết luận giới hạn vào nội dung bản gốc corpus, '
                         'không chứng nhận đủ mọi thủ tục sau sửa đổi hoặc tự gán mức xử phạt.',
  'ground_truth_articles': [{'law_id': '25/2018/TT-BCT',
                             'article_number': 1,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Sửa đổi Điểm c Khoản 4 Điều 10 như sau:\n'
                                                 '"c) Trường hợp cho sinh viên và người lao động thuê nhà '
                                                 '(bên thuê nhà không phải là một hộ gia đình):\n'
                                                 '- Đối với trường hợp bên thuê nhà có hợp đồng thuê nhà từ '
                                                 '12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực '
                                                 'tiếp ký hợp đồng mua bán điện hoặc đại diện bên thuê nhà '
                                                 'ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện '
                                                 'của chủ nhà);\n'
                                                 '- Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ '
                                                 'nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_25_2018_TT_BCT::ART-1'}],
  'keywords': ['cấp định mức điện 4 người',
               'hợp đồng 1 năm',
               'đăng ký tạm trú',
               'Thông tư 25/2018/TT-BCT',
               'chủ nhà sai'],
  'relevant_chunk_ids': ['housing_25_2018_tt_bct_art1_part3'],
  'expected_answer_points': ['Không có điều kiện sổ đỏ trong khoản được hỏi.',
                             'Kê khai đủ, tạm trú, 4 người = 1 định mức hộ.',
                             'Ký hợp đồng điện và cam kết thanh toán theo bản gốc; không suy mọi thủ tục/chế '
                             'tài.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Chỉ đọc bản gốc, '
                                   'bổ sung kê khai/cam kết, không suy 100% điều kiện hoặc xử phạt. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_038',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Trước khi ký hợp đồng thuê nhà, căn nhà đã bị kê biên thi hành án nhưng chủ nhà giấu. Chỉ đối '
              'chiếu điều kiện nhà cho thuê tại khoản 3 Điều 160 Luật Nhà ở 2023 (dẫn điểm d khoản 1), nhà '
              'này có đáp ứng điều kiện không; có thể từ khoản này tự quyết định hợp đồng vô hiệu và số tiền '
              'phải hoàn không?',
  'ground_truth_answer': 'Không đáp ứng điều kiện: khoản 3 Điều 160 yêu cầu nhà cho thuê đáp ứng điểm c, d, '
                         'đ khoản 1; điểm d yêu cầu không bị kê biên thi hành án hoặc các trường hợp ngăn '
                         'chặn được liệt kê. Nhưng khoản này không tự quyết định một hợp đồng cụ thể vô hiệu '
                         'do lừa dối hay số tiền hoàn trả/bồi thường. Cần căn cứ hiệu lực, xử lý giao dịch '
                         'và dữ kiện thanh toán cụ thể trước khi kết luận các hệ quả đó.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 160,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trường hợp nhà ở cho thuê thì ngoài điều kiện quy định tại '
                                                 'các điểm c, d và đ khoản 1 Điều này, nhà ở còn phải bảo '
                                                 'đảm chất lượng, an toàn cho bên thuê nhà ở, có đầy đủ hệ '
                                                 'thống điện, cấp nước, thoát nước, bảo đảm vệ sinh môi '
                                                 'trường, trừ trường hợp các bên có thỏa thuận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-160'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 160,
                             'clause': 1,
                             'point': 'd',
                             'annex': None,
                             'supporting_quote': 'Không bị kê biên để thi hành án hoặc để chấp hành quyết '
                                                 'định hành chính đã có hiệu lực pháp luật của cơ quan nhà '
                                                 'nước có thẩm quyền hoặc không thuộc trường hợp bị áp dụng '
                                                 'biện pháp khẩn cấp tạm thời, biện pháp ngăn chặn theo '
                                                 'quyết định của Tòa án hoặc cơ quan nhà nước có thẩm quyền;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-160'}],
  'keywords': ['nhà bị kê biên thi hành án',
               'hợp đồng vô hiệu',
               'Điều 160 Luật Nhà ở 2023',
               'Điều 478 BLDS 2015',
               'đòi lại tiền nhà trả trước'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art160'],
  'expected_answer_points': ['Nhà cho thuê chịu khoản 3 dẫn điểm d khoản 1 Điều 160.',
                             'Đã bị kê biên nên không đáp ứng điều kiện.',
                             'Không tự chốt vô hiệu, hoàn tiền hoặc bồi thường từ điều kiện giao dịch.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không tự kết luận vô hiệu do lừa dối hay hoàn mọi khoản; đúng khoản 3 '
                                   'Điều 160. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_039',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Hợp đồng thuê của Trang ghi trả tiền hằng tháng nhưng không nêu ngày. Ông Cường đòi ngày 1, '
              'Trang hẹn ngày 10. Theo khoản 1 Điều 481 BLDS 2015, cần xác định gì để biết ngày đến hạn; chỉ '
              'riêng hẹn ngày 10 có đủ kết luận chắc chắn không chậm trả không?',
  'ground_truth_answer': 'Khoản 1 Điều 481 ưu tiên thời hạn đã thỏa thuận; nếu không thỏa thuận thì theo tập '
                         'quán nơi trả tiền; không xác định được theo tập quán thì trả khi trả tài sản. Vì '
                         'chưa biết tập quán/các thỏa thuận bổ sung, không thể khẳng định ngày 10 chắc chắn '
                         'đúng hạn hoặc chậm hạn. Không thể bỏ qua bước xác định tập quán để tuyên bên thuê '
                         'hoàn toàn không vi phạm.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 481,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả đủ tiền thuê đúng thời hạn đã thoả '
                                                 'thuận; nếu không có thoả thuận về thời hạn trả tiền thuê '
                                                 'thì thời hạn trả tiền thuê được xác định theo tập quán nơi '
                                                 'trả tiền; nếu không thể xác định được thời hạn theo tập '
                                                 'quán thì bên thuê phải trả tiền khi trả lại tài sản thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-481'}],
  'keywords': ['thời hạn trả tiền thuê',
               'không thỏa thuận ngày trả',
               'tập quán',
               'khoản 2 Điều 481 BLDS 2015',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art481'],
  'expected_answer_points': ['Thỏa thuận → tập quán nơi trả tiền → khi trả tài sản nếu không xác định được.',
                             'Thiếu tập quán nên không khẳng định ngày 10 hợp lệ hay vi phạm.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Thời hạn trả tiền tại khoản 1 Điều 481; '
                                   'không bỏ tập quán để kết luận ngày 10 không vi phạm. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_040',
  'domain': 'thue_tro',
  'question_type': 'scenario',
  'question': 'Khi hết hạn thuê, Hoàng không hoàn trả chìa khóa và để rác lớn, hai bên xác nhận gây chi phí '
              'hợp lý 800.000 đồng. Hợp đồng cọc thỏa thuận rõ được khấu trừ chi phí thực tế do vi phạm hoàn '
              'trả phòng, và hai bên đồng ý đối trừ đúng 800.000 đồng này. Theo Điều 328 và khoản 1 Điều 482 '
              'BLDS 2015, xử lý cọc thế nào?',
  'ground_truth_answer': 'Khoản 1 Điều 482 yêu cầu trả tài sản như khi nhận trừ hao mòn tự nhiên hoặc đúng '
                         'tình trạng thỏa thuận, và cho yêu cầu bồi thường khi giảm giá trị ngoài hao mòn tự '
                         'nhiên. Điều 328 quy định cọc để bảo đảm giao kết/thực hiện, có cơ chế trả/trừ '
                         'nghĩa vụ theo việc thực hiện và thỏa thuận. Trong dữ kiện đã có thỏa thuận bảo đảm '
                         'và đồng ý đối trừ cụ thể, được trừ 800.000 đồng và hoàn phần cọc còn lại khi không '
                         'còn nghĩa vụ khác. Không gán vào Điều 482 một câu nguyên văn bắt buộc giao chìa '
                         'khóa không có trong nguồn.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Đặt cọc là việc một bên (sau đây gọi là bên đặt cọc) '
                                                 'giao cho bên kia (sau đây gọi là bên nhận đặt cọc) một '
                                                 'khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị '
                                                 'khác (sau đây gọi chung là tài sản đặt cọc) trong một thời '
                                                 'hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.\n'
                                                 '2. Trường hợp hợp đồng được giao kết, thực hiện thì tài '
                                                 'sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để '
                                                 'thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 482,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê phải trả lại tài sản thuê trong tình trạng như '
                                                 'khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình '
                                                 'trạng đã thoả thuận; nếu giá trị của tài sản thuê bị giảm '
                                                 'sút so với tình trạng khi nhận thì bên cho thuê có quyền '
                                                 'yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482'}],
  'keywords': ['trả phòng để lại rác',
               'không trả chìa khóa',
               'khấu trừ tiền cọc',
               'Điều 482 BLDS 2015',
               'Điều 328'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art328', 'housing_91_2015_qh13_art482'],
  'expected_answer_points': ['Trả phòng đúng tình trạng thỏa thuận trừ hao mòn tự nhiên.',
                             'Thỏa thuận cọc và đồng ý đối trừ đã được đề bài xác định.',
                             'Trừ đúng 800.000, trả phần còn lại nếu hết nghĩa vụ; không bịa quote chìa '
                             'khóa.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không bịa câu Điều 482 về chìa khóa; không mặc định cọc tự bảo đảm mọi '
                                   'khoản bồi thường. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'TT_041',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Trình tự, thủ tục thẩm duyệt thiết kế phòng cháy chữa cháy đối với tổ hợp kho xăng dầu đầu '
              'mối cấp 1 có sức chứa trên 50.000 m3 được quy định tại những văn bản nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['PCCC kho xăng dầu', 'thẩm duyệt PCCC', 'kho xăng dầu cấp 1', 'ngoài phạm vi'],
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
 {'id': 'TT_042',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Quy trình kê khai và hồ sơ miễn giảm thuế thu nhập cá nhân khi chuyển nhượng quyền sử dụng '
              'đất nông nghiệp vượt hạn mức tại Việt Nam được thực hiện như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['thuế chuyển nhượng đất', 'đất nông nghiệp', 'thuế thu nhập cá nhân', 'ngoài phạm vi'],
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
 {'id': 'TT_043',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': "Điều kiện và mức thuế trước bạ bổ sung (Additional Buyer's Stamp Duty - ABSD) để cá nhân "
              'người nước ngoài mua và sở hữu căn hộ chung cư tư nhân tại Singapore là bao nhiêu phần trăm?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['mua nhà Singapore', 'thuế ABSD', 'người nước ngoài mua chung cư', 'ngoài phạm vi'],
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
 {'id': 'TT_044',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Thủ tục và hồ sơ xin cấp giấy phép xây dựng mới nhà ở riêng lẻ đô thị loại I có tầng hầm theo '
              'quy định của Luật Xây dựng Việt Nam gồm những bản vẽ gì?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['giấy phép xây dựng', 'nhà có tầng hầm', 'Luật Xây dựng', 'ngoài phạm vi'],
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
 {'id': 'TT_045',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Quy định bắt buộc về phân loại chất thải rắn sinh hoạt tại nguồn và mức phạt tiền vi phạm tại '
              'thành phố Đà Nẵng theo đề án quản lý rác thải địa phương là bao nhiêu?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['phân loại rác thải tại nguồn', 'Đà Nẵng', 'Luật Bảo vệ môi trường', 'ngoài phạm vi'],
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
 {'id': 'TT_046',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Chủ nhà báo tháng sau tăng tiền thuê thêm 300.000 đồng. Chỉ với thông tin này có thể xác định '
              'mức tăng phù hợp hợp đồng và căn cứ pháp luật không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện. Cần hợp đồng còn hạn không, giá và cơ chế điều chỉnh đã thỏa '
                         'thuận thế nào, có cải tạo được bên thuê đồng ý và điều kiện khoản 2 Điều 170 Luật '
                         'Nhà ở 2023 không, hình thức/thời hạn thông báo ra sao. Điều 473 BLDS, Điều 170 và '
                         'điểm b khoản 3 Điều 172 là căn cứ đối chiếu, không cho biết mọi điều khoản tăng '
                         'đều hợp lệ. Cũng không thể từ đó kết luận kết quả một vụ kiện.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 473,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Giá thuê do các bên thoả thuận hoặc do người thứ ba xác '
                                                 'định theo yêu cầu của các bên, trừ trường hợp luật có quy '
                                                 'định khác.\n'
                                                 '2. Trường hợp không có thỏa thuận hoặc thỏa thuận không rõ '
                                                 'ràng thì giá thuê được xác định theo giá thị trường tại '
                                                 'địa điểm và thời điểm giao kết hợp đồng thuê.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-473'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 170,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Bên cho thuê và bên thuê nhà ở được thỏa thuận về thời '
                                                 'hạn thuê, giá thuê và hình thức trả tiền thuê nhà ở theo '
                                                 'định kỳ hoặc trả một lần; trường hợp Nhà nước có quy định '
                                                 'về giá thuê nhà ở thì các bên phải thực hiện theo quy định '
                                                 'đó.\n'
                                                 '2. Trường hợp bên cho thuê thực hiện cải tạo nhà ở và được '
                                                 'bên thuê đồng ý thì bên cho thuê được quyền điều chỉnh giá '
                                                 'thuê nhà ở nếu thời gian cho thuê còn lại từ một phần ba '
                                                 'thời hạn của hợp đồng thuê nhà ở trở',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': 'b',
                             'annex': None,
                             'supporting_quote': 'Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['tăng tiền thuê 300k',
               'khởi kiện chủ nhà',
               'thiếu dữ kiện',
               'thời hạn hợp đồng',
               'Điều 473 BLDS 2015',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art473',
                         'housing_27_2023_qh15_art170',
                         'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Thiếu thời hạn, giá/thỏa thuận điều chỉnh và thông tin cải tạo.',
                             'Đối chiếu Điều 473, 170 và điểm b khoản 3 Điều 172.',
                             'Không kết luận từ riêng tăng 300.000 hoặc dự đoán kết quả vụ kiện.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Phân biệt khả năng khởi kiện với tính '
                                   'hợp pháp giá thuê; không coi mọi điều khoản tăng đều hợp lệ. Rubric '
                                   'không giả định có điều khoản tăng là luôn hợp lệ. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'TT_047',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Tôi thuê phòng trọ chuyển đi đột ngột thì chủ nhà có được quyền giữ lại toàn bộ 3 triệu đồng '
              'tiền cọc của tôi không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện. Điều 328 BLDS 2015 có chế độ xử lý cọc mặc định khi thực hiện '
                         'hoặc từ chối thực hiện hợp đồng, trừ thỏa thuận khác; không có điều khoản phạt '
                         'riêng chưa đồng nghĩa cọc phải hoàn. Cần phạm vi bảo đảm của cọc, thỏa thuận, lý '
                         'do/căn cứ chấm dứt, thời hạn/hình thức báo và nghĩa vụ còn lại. Khoản 3, 4 Điều '
                         '172 Luật Nhà ở 2023 phân biệt căn cứ bên thuê chấm dứt với yêu cầu báo trước; có '
                         'lý do chấm dứt cũng không tự xác định toàn bộ số cọc.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 328,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Đặt cọc là việc một bên (sau đây gọi là bên đặt cọc) '
                                                 'giao cho bên kia (sau đây gọi là bên nhận đặt cọc) một '
                                                 'khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị '
                                                 'khác (sau đây gọi chung là tài sản đặt cọc) trong một thời '
                                                 'hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.\n'
                                                 '2. Trường hợp hợp đồng được giao kết, thực hiện thì tài '
                                                 'sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để '
                                                 'thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở khi thuộc một trong các trường hợp sau '
                                                 'đây:\n'
                                                 'a) Bên cho thuê nhà ở không sửa chữa nhà ở khi có hư hỏng '
                                                 'nặng;\n'
                                                 'b) Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;\n'
                                                 'c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người '
                                                 'thứ ba.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['chuyển đi đột ngột',
               'giữ 3 triệu tiền cọc',
               'thiếu dữ kiện',
               'Điều 328 BLDS',
               'Điều 172 Luật Nhà ở 2023'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art328', 'housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Chưa đủ dữ kiện xử lý số cọc.',
                             'Cần phạm vi bảo đảm, thỏa thuận, căn cứ chấm dứt, báo trước và nghĩa vụ còn '
                             'lại.',
                             'Điều 328 có chế độ mặc định dù không thỏa thuận phạt riêng.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Không đồng nhất thiếu điều khoản phạt '
                                   'cọc với không mất; không cho miễn mọi nghĩa vụ khi có lý do đi. Rubric '
                                   'bao phủ chế độ cọc mặc định, không chỉ điều khoản phạt. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'TT_048',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Tôi để xe máy ở sân khu trọ bị kẻ gian đột nhập bẻ khóa trộm mất thì chủ nhà trọ có trách '
              'nhiệm phải đền tiền xe máy cho tôi không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện. Điều 554 BLDS 2015 quy định hợp đồng gửi giữ, khoản 4 Điều 557 '
                         'yêu cầu bên giữ bồi thường nếu làm mất/hư hỏng, trừ bất khả kháng. Cần biết có '
                         'thỏa thuận/giao nhận gửi giữ xe hay chỉ dùng sân chung, nội dung cam kết bảo quản, '
                         'diễn biến mất xe và ngoại lệ có áp dụng không. Không chỉ từ có/không thu phí mà tự '
                         'kết luận quan hệ gửi giữ hoặc trách nhiệm bồi thường; cũng không mặc định có gửi '
                         'giữ là luôn phải bồi thường.',
  'ground_truth_articles': [{'law_id': '91/2015/QH13',
                             'article_number': 554,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Điều 554. Hợp đồng gửi giữ tài sản Hợp đồng gửi giữ tài '
                                                 'sản là sự thỏa thuận giữa các bên, theo đó bên giữ nhận '
                                                 'tài sản của bên gửi để bảo quản và trả lại chính tài sản '
                                                 'đó cho bên gửi khi hết thời hạn hợp đồng, bên gửi phải trả '
                                                 'tiền công cho bên giữ, trừ trường hợp gửi giữ không phải '
                                                 'trả tiền công.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-12::ART-554'},
                            {'law_id': '91/2015/QH13',
                             'article_number': 557,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Phải bồi thường thiệt hại, nếu làm mất, hư hỏng tài sản '
                                                 'gửi giữ, trừ trường hợp bất khả kháng.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::BLDS_91_2015_QH13::PART-thứ '
                                                 'ba::CHAP-XVI::SEC-12::ART-557'}],
  'keywords': ['mất xe máy ở phòng trọ',
               'chủ nhà đền xe không',
               'thiếu dữ kiện',
               'hợp đồng gửi giữ tài sản',
               'sân xe tự quản'],
  'relevant_chunk_ids': ['housing_91_2015_qh13_art554', 'housing_91_2015_qh13_art557'],
  'expected_answer_points': ['Thiếu căn cứ xác lập/giao nhận gửi giữ và điều khoản bảo quản.',
                             'Điều 557 có ngoại lệ bất khả kháng.',
                             'Không chốt trách nhiệm chỉ từ sân trọ, thu phí hay sự kiện mất xe.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'hard',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điều 554–557 thực sự có trong BLDS corpus; thêm nguồn và ngoại lệ bất '
                                   'khả kháng, không phân loại out_of_scope. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'TT_049',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Hóa đơn tiền điện tháng này của tôi tại phòng trọ là 800.000 đồng thì chủ nhà tính giá như '
              'vậy có bị đắt quá và vi phạm pháp luật không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện từ tổng tiền 800.000 đồng. Cần kỳ hóa đơn/ngày áp dụng, chỉ số và '
                         'sản lượng kWh, đơn giá, cách tính thuế, điều kiện hợp đồng mua điện, số người kê '
                         'khai/định mức và chứng từ liên quan. Khoản 5 Điều 1 bản gốc Thông tư 25/2018 trong '
                         'corpus phân biệt các điều kiện mua điện; bảng Quyết định 2699 ngày 11/10/2024 là '
                         'snapshot lịch sử chưa VAT. Corpus thiếu lịch sử sửa đổi/chuyển tiếp để tự áp hai '
                         'bản này cho mọi kỳ, nên chưa kết luận hóa đơn đúng hay vi phạm.',
  'ground_truth_articles': [{'law_id': '25/2018/TT-BCT',
                             'article_number': 1,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Sửa đổi Điểm c Khoản 4 Điều 10 như sau:\n'
                                                 '"c) Trường hợp cho sinh viên và người lao động thuê nhà '
                                                 '(bên thuê nhà không phải là một hộ gia đình):\n'
                                                 '- Đối với trường hợp bên thuê nhà có hợp đồng thuê nhà từ '
                                                 '12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực '
                                                 'tiếp ký hợp đồng mua bán điện hoặc đại diện bên thuê nhà '
                                                 'ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện '
                                                 'của chủ nhà);\n'
                                                 '- Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ '
                                                 'nhà',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_25_2018_TT_BCT::ART-1'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 1,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Giá bán điện quy định tại Phụ lục kèm theo Quyết định này '
                                                 'chưa bao gồm thuế giá trị gia tăng.',
                             'source_record_id': 'DOC::QD_2699_QD_BCT::ART-1',
                             'record_type': 'article'},
                            {'law_id': '2699/QĐ-BCT',
                             'article_number': 'PL',
                             'clause': None,
                             'point': None,
                             'annex': 'Phụ lục',
                             'supporting_quote': '4.1\tGiá bán lẻ điện sinh hoạt\t\n'
                                                 '\tBậc 1: Cho kWh từ 0 - 50\t1.893\n'
                                                 '\tBậc 2: Cho kWh từ 51 - 100\t1.956\n'
                                                 '\tBậc 3: Cho kWh từ 101 - 200\t2.271\n'
                                                 '\tBậc 4: Cho kWh từ 201 - 300\t2.860\n'
                                                 '\tBậc 5: Cho kWh từ 301 - 400\t3.197\n'
                                                 '\tBậc 6: Cho kWh từ 401 trở lên\t3.302',
                             'record_type': 'annex',
                             'source_record_id': 'QD_2699_QD_BCT::SUPPLEMENT::31'}],
  'keywords': ['tiền điện 800k',
               'tính tiền điện đắt không',
               'thiếu dữ kiện',
               'chỉ số công tơ kWh',
               'Thông tư 25/2018',
               'Quyết định 2699/QĐ-BCT'],
  'relevant_chunk_ids': ['housing_25_2018_tt_bct_art1_part3',
                         'housing_2699_q_bct_art1',
                         'housing_2699_q_bct_annex_artpl_part1',
                         'housing_2699_q_bct_annex_artpl_part2',
                         'housing_2699_q_bct_annex_artpl_part3'],
  'expected_answer_points': ['Thiếu kỳ áp dụng, kWh, đơn giá, thuế và điều kiện/định mức.',
                             'Bảng 11/10/2024 lịch sử, bản gốc 2018 không tự chứng minh mọi kỳ.',
                             'Không kết luận chỉ từ tổng tiền.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Negative thiếu kỳ '
                                   'hóa đơn, sản lượng, điều kiện và lịch sử áp dụng; không áp bảng cũ làm '
                                   'giá mọi kỳ. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu '
                                   'có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết luận '
                                   'đủ căn cứ về cá nhân.'}},
 {'id': 'TT_050',
  'domain': 'thue_tro',
  'question_type': 'negative',
  'question': 'Theo Luật Nhà ở 2023, người thuê phòng trọ muốn chuyển đi chỉ cần nhắn tin báo trước cho chủ '
              'nhà 24 giờ là được coi là chấm dứt hợp đồng hợp pháp đúng không?',
  'ground_truth_answer': 'Không thể coi chỉ nhắn tin 24 giờ là đương nhiên hợp pháp. Khoản 4 Điều 172 Luật '
                         'Nhà ở 2023 mặc định báo trước ít nhất 30 ngày bằng văn bản hoặc hình thức khác '
                         'theo thỏa thuận, trừ thỏa thuận khác về hạn. Nếu hợp đồng có thỏa thuận hợp lệ về '
                         '24 giờ cần đối chiếu thỏa thuận đó; đồng thời phải có căn cứ chấm dứt phù hợp, '
                         'không chỉ đủ báo trước. Chưa biết hợp đồng, căn cứ chấm dứt và thiệt hại nên không '
                         'tự kết luận mọi trường hợp 24 giờ đều trái luật hoặc phải bồi thường.',
  'ground_truth_articles': [{'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp '
                                                 'đồng thuê nhà ở khi thuộc một trong các trường hợp sau '
                                                 'đây:\n'
                                                 'a) Bên cho thuê nhà ở không sửa chữa nhà ở khi có hư hỏng '
                                                 'nặng;\n'
                                                 'b) Bên cho thuê nhà ở tăng giá thuê nhà ở bất hợp lý hoặc '
                                                 'tăng giá thuê mà không thông báo cho bên thuê nhà ở biết '
                                                 'trước theo thỏa thuận trong hợp đồng;\n'
                                                 'c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người '
                                                 'thứ ba.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'},
                            {'law_id': '27/2023/QH15',
                             'article_number': 172,
                             'clause': 4,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải '
                                                 'thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa '
                                                 'thuận trong hợp đồng cho bên kia biết trước ít nhất 30 '
                                                 'ngày, trừ trường hợp các bên có thỏa thuận khác; trường '
                                                 'hợp vi phạm quy định tại khoản này mà gây thiệt hại thì '
                                                 'phải bồi thường theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172'}],
  'keywords': ['báo trước 24 giờ',
               'tiền đề sai',
               'báo trước ít nhất 30 ngày',
               'khoản 3 Điều 172 Luật Nhà ở 2023',
               'chấm dứt trái luật'],
  'relevant_chunk_ids': ['housing_27_2023_qh15_art172'],
  'expected_answer_points': ['Không đồng nhất tin nhắn 24 giờ với tự động hợp pháp.',
                             'Mặc định 30 ngày, có ngoại lệ thỏa thuận và hình thức theo hợp đồng.',
                             'Cần căn cứ chấm dứt, hợp đồng và thiệt hại trước khi kết luận.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên '
                                   'thuê khoản 3, báo trước khoản 4. Bảo lưu thỏa thuận khác; 24 giờ không '
                                   'tự hợp pháp hoặc tự trái luật trong mọi trường hợp. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}}]
