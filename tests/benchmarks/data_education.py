"""Snapshot questions rebound to official original sources on 2026-10-26."""

EDUCATION_QUESTIONS = [{'id': 'GD_001',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Theo khoản 2 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, sinh viên được bảo đảm những quyền '
              'gì về đối xử và thông tin học tập, rèn luyện?',
  'ground_truth_answer': 'Sinh viên được tôn trọng và đối xử bình đẳng; được cung cấp đầy đủ thông tin cá '
                         'nhân về học tập, rèn luyện; được phổ biến nội quy, quy chế đào tạo, rèn luyện và '
                         'các chế độ, chính sách của Nhà nước liên quan đến sinh viên.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được tôn trọng và đối xử bình đẳng; được cung cấp đầy đủ '
                                                 'thông tin cá nhân về việc học tập, rèn luyện theo quy định '
                                                 'của cơ sở giáo dục đại học; được phổ biến nội quy, quy chế '
                                                 'về đào tạo, rèn luyện và các chế độ, chính sách của Nhà '
                                                 'nước có liên quan đến sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['quyền sinh viên', 'thông tin học tập', 'bình đẳng'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part1'],
  'expected_answer_points': ['Tôn trọng, đối xử bình đẳng.',
                             'Đầy đủ thông tin cá nhân về học tập/rèn luyện.',
                             'Phổ biến nội quy, quy chế và chính sách liên quan.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus Điều 10 Thông tư 08 thiếu khoản quy đổi; thay bằng quyền được '
                                   'thông tin có nguồn đầy đủ. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_002',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Theo điểm a khoản 2 Điều 7 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, danh hiệu cá nhân của sinh '
              'viên được ghi nhận, lưu trữ ở đâu?',
  'ground_truth_answer': 'Danh hiệu cá nhân được lưu vào hồ sơ quản lý sinh viên. Đây là việc ghi nhận danh '
                         'hiệu khen thưởng, không phải bảng phân loại học lực theo GPA.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 7,
                             'clause': 2,
                             'point': 'a',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với cá nhân:\n'
                                                 '- Danh hiệu cá nhân gồm 3 loại: Khá, Giỏi, Xuất sắc.\n'
                                                 '- Tiêu chuẩn xếp loại:\n'
                                                 '+ Đạt danh hiệu sinh viên Khá: xếp loại học tập và rèn '
                                                 'luyện từ khá trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Giỏi: xếp loại học tập từ giỏi '
                                                 'trở lên và xếp loại rèn luyện từ tốt trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Xuất sắc: kết quả học tập đạt từ '
                                                 '3,6 (thang Điểm 4) hoặc từ 9,0 (thang Điểm 10) trở lên và '
                                                 'xếp loại rèn luyện xuất sắc.\n'
                                                 '- Danh hiệu cá nhân được lưu',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-7'}],
  'keywords': ['danh hiệu cá nhân', 'hồ sơ quản lý sinh viên', 'Điều 7'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art7'],
  'expected_answer_points': ['Lưu vào hồ sơ quản lý sinh viên.',
                             'Phân biệt danh hiệu khen thưởng với phân loại học lực.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus không có bảng xếp loại GPA được đáp án dẫn; thay bằng lưu danh '
                                   'hiệu đã có nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_003',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Theo điểm c khoản 1 Điều 9 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, đình chỉ học tập có thời '
              'hạn áp dụng cho trường hợp nào và có các mức thời hạn nào?',
  'ground_truth_answer': 'Áp dụng khi sinh viên đang bị cảnh cáo mà vẫn vi phạm kỷ luật, vi phạm nghiêm '
                         'trọng các hành vi không được làm, hoặc bị xử phạt tù nhưng cho hưởng án treo. Thủ '
                         'trưởng cơ sở giáo dục đại học căn cứ quy chế đào tạo quyết định đình chỉ một học '
                         'kỳ, một năm học hoặc theo thời gian bị phạt tù nhưng cho hưởng án treo.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': 1,
                             'point': 'c',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đình chỉ học tập có thời hạn: áp dụng đối với những sinh '
                                                 'viên đang trong thời gian bị cảnh cáo mà vẫn vi phạm kỷ '
                                                 'luật hoặc vi phạm nghiêm trọng các hành vi sinh viên không '
                                                 'được làm; sinh viên vi phạm pháp luật bị xử phạt tù nhưng '
                                                 'cho hưởng án treo. Tùy từng trường hợp cụ thể, Thủ trưởng '
                                                 'cơ sở giáo dục đại học căn cứ vào quy chế đào tạo để quyết '
                                                 'định thời hạn đình chỉ học tập theo các mức: đình chỉ một '
                                                 'học kỳ, đình chỉ một năm học hoặc đình chỉ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'}],
  'keywords': ['đình chỉ học tập', 'thời hạn', 'án treo'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art9'],
  'expected_answer_points': ['Các trường hợp tại điểm c khoản 1 Điều 9.',
                             'Một học kỳ, một năm học hoặc thời gian án treo; Thủ trưởng quyết định theo quy '
                             'chế.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Đoạn Điều 11 corpus rút gọn, khác kết cấu nguồn chính thức; dùng điều '
                                   'kiện kỷ luật rõ nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_004',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Sinh viên hết thời hạn đình chỉ học tập phải xuất trình chứng nhận gì để cơ sở giáo dục đại '
              'học xem xét tiếp nhận học tiếp theo khoản 3 Điều 11 Quy chế kèm Thông tư 10/2016/TT-BGDĐT?',
  'ground_truth_answer': 'Phải xuất trình chứng nhận của địa phương nơi cư trú về chấp hành tốt nghĩa vụ '
                         'công dân; chứng nhận của cơ quan có thẩm quyền về chấp hành xong hình phạt tù '
                         'nhưng cho hưởng án treo đối với trường hợp tương ứng, để cơ sở giáo dục đại học '
                         'xem xét tiếp nhận nếu đủ điều kiện. Hết thời hạn đình chỉ không tự động thay thế '
                         'việc xem xét các điều kiện.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 3,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với trường hợp đình chỉ học tập có thời hạn: khi hết '
                                                 'thời hạn đình chỉ, sinh viên phải xuất trình chứng nhận '
                                                 'của địa phương (cấp xã, phường, thị trấn) nơi cư trú về '
                                                 'việc chấp hành tốt nghĩa vụ công dân tại địa phương; chứng '
                                                 'nhận của cơ quan có thẩm quyền về việc đã chấp hành xong '
                                                 'hình phạt tù nhưng cho hưởng án treo để cơ sở giáo dục đại '
                                                 'học xem xét, tiếp nhận vào học tiếp nếu đủ điều kiện.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'}],
  'keywords': ['hết đình chỉ', 'tiếp nhận học tiếp', 'chứng nhận địa phương'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art11'],
  'expected_answer_points': ['Chứng nhận chấp hành nghĩa vụ công dân tại địa phương.',
                             'Chứng nhận chấp hành xong án treo trong trường hợp tương ứng.',
                             'Cơ sở xem xét tiếp nhận nếu đủ điều kiện.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không giữ kết luận thời gian học tối đa thiếu nguồn; thay điều kiện tiếp '
                                   'nhận sau đình chỉ. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_005',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Điểm g khoản 3 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT ghi nhận những quyền nào về nghỉ '
              'học, tiến độ học và chuyển trường?',
  'ground_truth_answer': 'Sinh viên được nghỉ học tạm thời, tạm ngừng học, học theo tiến độ chậm hoặc nhanh, '
                         'học cùng lúc hai chương trình, chuyển trường theo quy chế đào tạo của Bộ Giáo dục '
                         'và Đào tạo; được nghỉ hè, nghỉ Tết, nghỉ lễ theo quy định. Điều này ghi nhận quyền '
                         'có điều kiện theo quy chế, không quy định thủ tục rút học phần hay hệ quả điểm F.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 3,
                             'point': 'g',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Nghỉ học tạm thời, tạm ngừng học, học theo tiến độ chậm, '
                                                 'tiến độ nhanh, học cùng lúc hai chương trình, chuyển '
                                                 'trường theo quy định của quy chế về đào tạo của Bộ Giáo '
                                                 'dục và Đào tạo; được nghỉ hè, nghỉ tết, nghỉ lễ theo quy '
                                                 'định.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['nghỉ học tạm thời', 'tiến độ học', 'chuyển trường'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part1',
                         'education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Nghỉ học tạm thời/tạm ngừng.',
                             'Tiến độ chậm, nhanh, hai chương trình, chuyển trường theo quy chế đào tạo.',
                             'Nghỉ hè, Tết, lễ; không suy ra thủ tục rút học phần.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus Điều 9 không chứa quyền rút học phần/điểm F; thay quyền nghỉ học '
                                   'có trong corpus. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_006',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Người học trong các cơ sở giáo dục có những quyền cơ bản nào theo quy định tại Luật Giáo dục '
              '2019?',
  'ground_truth_answer': 'Điều 83 Luật Giáo dục 2019 ghi nhận: giáo dục/học tập phát triển toàn diện; được '
                         'tôn trọng, bình đẳng, phát triển tài năng và có thông tin học tập/rèn luyện; học '
                         'vượt/rút ngắn/kéo dài/lưu ban theo quy định; học trong môi trường an toàn lành '
                         'mạnh; được cấp văn bằng, chứng chỉ, xác nhận khi hoàn thành theo quy định; tham '
                         'gia đoàn thể/xã hội; sử dụng cơ sở vật chất, thư viện, trang thiết bị; kiến nghị '
                         'trực tiếp hoặc qua đại diện; hưởng ưu tiên tuyển dụng vào cơ quan nhà nước nếu tốt '
                         'nghiệp giỏi và đạo đức tốt; cử đại diện tham gia hội đồng trường theo quy định.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 83,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Được giáo dục, học tập để phát triển toàn diện và phát '
                                                 'huy tốt nhất tiềm năng của bản thân.\n'
                                                 '2. Được tôn trọng; bình đẳng về cơ hội giáo dục và học '
                                                 'tập; được phát triển tài năng, năng khiếu, sáng tạo, phát '
                                                 'minh; được cung cấp đầy đủ thông tin về việc học tập, rèn '
                                                 'luyện của mình.\n'
                                                 '3. Được học vượt lớp, học rút ngắn thời gian thực hiện '
                                                 'chương trình, học ở độ tuổi cao hơn tuổi quy định, học kéo '
                                                 'dài thời gian, học lưu ban, được tạo điều kiện để học',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-83'}],
  'keywords': ['quyền của người học',
               'Điều 83 Luật Giáo dục 2019',
               'bình đẳng cơ hội',
               'học vượt lớp',
               'chính sách học bổng'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art83'],
  'expected_answer_points': ['Nêu các quyền tại đủ 10 khoản Điều 83.',
                             'Không gán quyền học bổng hay phân công công tác vào Điều 83.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Đáp án cũ gán quyền học bổng/cử tuyển không nằm Điều 83 và bỏ các quyền '
                                   'khác. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_007',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Người học có những nhiệm vụ và nghĩa vụ cơ bản nào theo quy định tại Luật Giáo dục 2019?',
  'ground_truth_answer': 'Theo Điều 82 Luật Giáo dục 2019, người học có các nhiệm vụ sau đây: 1) Học tập, '
                         'rèn luyện theo chương trình, kế hoạch giáo dục, quy tắc ứng xử của cơ sở giáo dục; '
                         '2) Tôn trọng nhà giáo, cán bộ quản lý, viên chức, nhân viên của cơ sở giáo dục; '
                         'đoàn kết, giúp đỡ lẫn nhau trong học tập, rèn luyện; thực hiện nội quy, điều lệ, '
                         'quy chế của cơ sở giáo dục; chấp hành pháp luật của Nhà nước; 3) Tham gia lao động '
                         'và hoạt động xã hội, hoạt động bảo vệ môi trường phù hợp với lứa tuổi, sức khỏe và '
                         'năng lực; 4) Giữ gìn, bảo vệ tài sản của cơ sở giáo dục; 5) Góp phần xây dựng, bảo '
                         'vệ và phát huy truyền thống của cơ sở giáo dục.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 82,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Học tập, rèn luyện theo chương trình, kế hoạch giáo '
                                                 'dục, quy tắc ứng xử của cơ sở giáo dục.\n'
                                                 '2. Tôn trọng nhà giáo, cán bộ và người lao động của cơ sở '
                                                 'giáo dục; đoàn kết, giúp đỡ lẫn nhau trong học tập, rèn '
                                                 'luyện; thực hiện nội quy, điều lệ, quy chế của cơ sở giáo '
                                                 'dục; chấp hành quy định của pháp luật.\n'
                                                 '3. Tham gia lao động và hoạt động xã hội, hoạt động bảo vệ '
                                                 'môi trường phù hợp với lứa tuổi, sức khỏe và năng lực.\n'
                                                 '4. Giữ gìn, bảo vệ tài sản',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-82'}],
  'keywords': ['nhiệm vụ của người học',
               'nghĩa vụ của người học',
               'Điều 82 Luật Giáo dục 2019',
               'tôn trọng nhà giáo',
               'bảo vệ tài sản'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art82'],
  'expected_answer_points': ['Học tập, rèn luyện theo đúng chương trình và kế hoạch đào tạo.',
                             'Tôn trọng nhà giáo, cán bộ quản lý; chấp hành nội quy, quy chế và pháp luật.',
                             'Giữ gìn, bảo vệ tài sản và xây dựng truyền thống của cơ sở giáo dục.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu trực tiếp nhiệm vụ của '
                                   'người học theo Điều 82 Luật Giáo dục 2019.'}},
 {'id': 'GD_008',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Những hành vi nào bị nghiêm cấm trong cơ sở giáo dục theo quy định tại Luật Giáo dục 2019?',
  'ground_truth_answer': 'Theo Điều 22 Luật Giáo dục 2019, các hành vi bị nghiêm cấm trong cơ sở giáo dục '
                         'bao gồm: 1) Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ, nhân '
                         'viên của cơ sở giáo dục và người học; 2) Xuyên tạc nội dung giáo dục; 3) Gian lận '
                         'trong học tập, kiểm tra, thi cử, tuyển sinh; 4) Hút thuốc; uống rượu, bia; gây rối '
                         'an ninh, trật tự trong cơ sở giáo dục và nơi công cộng; 5) Ép buộc học sinh học '
                         'thêm để thu tiền; 6) Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp '
                         'tiền hoặc hiện vật.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 22,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà '
                                                 'giáo, cán bộ, người lao động của cơ sở giáo dục và người '
                                                 'học.\n'
                                                 '2. Xuyên tạc nội dung giáo dục.\n'
                                                 '3. Gian lận trong học tập, kiểm tra, thi, tuyển sinh.\n'
                                                 '4. Hút thuốc; uống rượu, bia; gây rối an ninh, trật tự.\n'
                                                 '5. Ép buộc học sinh học thêm để thu tiền.\n'
                                                 '6. Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng '
                                                 'góp tiền hoặc hiện vật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-I::ART-22'}],
  'keywords': ['hành vi bị nghiêm cấm',
               'gian lận thi cử',
               'xúc phạm nhân phẩm',
               'Điều 22 Luật Giáo dục 2019',
               'cơ sở giáo dục'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art22'],
  'expected_answer_points': ['Cấm xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo và người học.',
                             'Cấm gian lận trong học tập, kiểm tra, thi cử và tuyển sinh.',
                             'Cấm hút thuốc lá, uống rượu bia, gây rối an ninh trật tự và ép buộc học thêm '
                             'thu tiền.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu các hành vi bị nghiêm cấm '
                                   'theo Điều 22 Luật Giáo dục 2019.'}},
 {'id': 'GD_009',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Quy chế công tác học sinh, sinh viên trong cơ sở giáo dục đại học quy định sinh viên có những '
              'quyền cơ bản nào?',
  'ground_truth_answer': 'Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT ghi nhận: được nhận vào đúng ngành '
                         'khi đủ điều kiện; tôn trọng/bình đẳng và thông tin; tạo điều kiện học tập, nghiên '
                         'cứu, sử dụng thư viện/trang thiết bị, chăm sóc sức khỏe, hoạt động/giao lưu, nghỉ '
                         'học và tiến độ theo quy chế; xét các chế độ, học bổng/miễn giảm theo quy định; góp '
                         'ý/giám sát, kiến nghị, đề đạt và khiếu nại lên Thủ trưởng; xét vào ký túc xá/ưu '
                         'tiên theo quy định; cấp văn bằng, bảng điểm, giấy tờ cho sinh viên đủ điều kiện '
                         'tốt nghiệp.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Được nhận vào học đúng ngành, nghề đã đăng ký dự tuyển '
                                                 'nếu đủ các Điều kiện trúng tuyển theo quy định của Bộ Giáo '
                                                 'dục và Đào tạo và cơ sở giáo dục đại học.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['quyền của sinh viên',
               'Điều 5 Thông tư 10/2016',
               'xét học bổng',
               'sử dụng thư viện',
               'khiếu nại'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part1',
                         'education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Đủ bảy khoản quyền Điều 5, với điều kiện theo quy chế/chính sách.',
                             'Quyền thông tin, điều kiện học/nghiên cứu, kiến nghị/khiếu nại.',
                             'Quyền ký túc xá và văn bằng có điều kiện, không hứa mọi quyền lợi tự động.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bao phủ quyền ký túc xá/văn bằng và giới hạn theo quy chế, không bịa '
                                   'quyền đối thoại. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_010',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Sinh viên đại học có những nghĩa vụ và nhiệm vụ gì theo Quy chế công tác học sinh, sinh viên '
              'trong bản văn được hỏi?',
  'ground_truth_answer': 'Điều 4 Quy chế kèm Thông tư 10/2016/TT-BGDĐT quy định: chấp hành pháp luật/quy '
                         'chế; học tập/rèn luyện theo chương trình, kế hoạch; tôn trọng nhà giáo/cán bộ và '
                         'đoàn kết; giữ gìn tài sản/truyền thống; khám sức khỏe đầu khóa và định kỳ; đóng '
                         'học phí, BHYT đầy đủ đúng hạn; tham gia lao động công ích/tình nguyện/xã hội phù '
                         'hợp sức khỏe, năng lực; nghĩa vụ làm việc hoặc bồi hoàn khi được Nhà nước điều '
                         'động theo chính sách học bổng nêu tại khoản 8; phòng chống gian lận/tiêu cực, báo '
                         'cáo vi phạm; tham gia bảo đảm an ninh/trật tự, an toàn giao thông và phòng tệ nạn; '
                         'nhiệm vụ khác theo quy định.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 4,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Chấp hành chủ trương, đường lối của Đảng, chính sách, '
                                                 'pháp luật của Nhà nước, điều lệ trường đại học và các quy '
                                                 'chế, nội quy của cơ sở giáo dục đại học.\n'
                                                 '2. Học tập, rèn luyện theo chương trình, kế hoạch giáo '
                                                 'dục, đào tạo của cơ sở giáo dục đại học; chủ động, tích '
                                                 'cực tự học, nghiên cứu, sáng tạo và rèn luyện đạo đức, lối '
                                                 'sống.\n'
                                                 '3. Tôn trọng nhà giáo, cán bộ quản lý, viên chức và nhân '
                                                 'viên của cơ sở giáo dục đại học; đoàn kết, giúp đỡ lẫn '
                                                 'nhau',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-4'}],
  'keywords': ['nhiệm vụ của sinh viên',
               'nghĩa vụ sinh viên',
               'Điều 4 Thông tư 10/2016',
               'đóng học phí',
               'bảo hiểm y tế'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art4'],
  'expected_answer_points': ['Các nghĩa vụ tại đủ 11 khoản Điều 4, giữ điều kiện áp dụng.',
                             'Không gán một thời hạn hoàn thành học tập cụ thể khi Điều 4 không quy định.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không gán mốc hoàn thành chưa có; bao phủ các nghĩa vụ chính đúng Điều '
                                   '4. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_011',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Những hành vi nào sinh viên đại học tuyệt đối không được làm theo Quy chế công tác học sinh, '
              'sinh viên ban hành kèm Thông tư 10/2016/TT-BGDĐT?',
  'ground_truth_answer': 'Điều 6 Quy chế kèm Thông tư 10/2016/TT-BGDĐT cấm: xúc phạm/xâm phạm người khác; '
                         'gian lận học tập/thi cử, học/thi hộ và sao chép/làm hộ bài; hút thuốc, rượu bia '
                         'trong trường và say khi đến lớp; tụ tập/biểu tình/khiếu kiện trái pháp luật, tệ '
                         'nạn/gây rối; đua xe/cổ vũ trái phép; đánh bạc; các hành vi về vũ khí, chất nổ, ma '
                         'túy, dược/hóa chất cấm, tài liệu cấm và hoạt động mê tín/tôn giáo được khoản 7 mô '
                         'tả; tổ chức/hoạt động chính trị trái pháp luật hoặc hoạt động tập thể mang danh cơ '
                         'sở khi chưa cho phép; đăng tải/chia sẻ nội dung dung tục, bạo lực, xâm phạm an '
                         'ninh, xuyên tạc, vu khống/xúc phạm trên mạng theo khoản 9; các hoạt động vi phạm '
                         'pháp luật khác.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 6,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà '
                                                 'giáo, cán bộ quản lý, viên chức, nhân viên, người học của '
                                                 'cơ sở giáo dục đại học và người khác.\n'
                                                 '2. Gian lận trong học tập, kiểm tra, thi cử như: quay cóp, '
                                                 'mang tài liệu vào phòng thi, xin điểm; học, thi, thực tập, '
                                                 'trực hộ người khác hoặc nhờ người khác học, thi, thực tập, '
                                                 'trực hộ; sao chép, nhờ hoặc làm hộ tiểu luận, đồ án, khóa '
                                                 'luận tốt nghiệp; tổ chức hoặc tham gia tổ chức thi hộ hoặc '
                                                 'các',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-6'}],
  'keywords': ['hành vi sinh viên không được làm',
               'thi hộ',
               'nhờ thi hộ',
               'đánh bạc',
               'Điều 6 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art6'],
  'expected_answer_points': ['Bao phủ 10 khoản Điều 6 và đúng điều kiện/đối tượng hành vi.',
                             'Không thay danh mục bằng khung kỷ luật hay chế tài chưa có nguồn.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Loại mô tả thêm; bao phủ các nhóm hành vi đúng Điều 6. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_012',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Những hình thức kỷ luật nào được áp dụng đối với sinh viên vi phạm khuyết điểm theo Thông tư '
              '10/2016/TT-BGDĐT?',
  'ground_truth_answer': 'Khoản 1 Điều 9 Quy chế kèm Thông tư 10/2016/TT-BGDĐT cho nhắc nhở/phê bình tùy '
                         'tính chất, mức độ, hậu quả hoặc áp dụng một trong bốn hình thức: khiển trách; cảnh '
                         'cáo; đình chỉ học tập có thời hạn; buộc thôi học. Khiển trách cho lần đầu mức nhẹ; '
                         'cảnh cáo theo các trường hợp điểm b; đình chỉ theo điểm c với thời hạn một học kỳ, '
                         'một năm hoặc thời gian tù cho hưởng án treo tùy trường hợp; buộc thôi học theo các '
                         'điều kiện điểm d. Không có quy tắc mọi vi phạm đều phải áp ngay một trong bốn hình '
                         'thức.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Những sinh viên có hành vi vi phạm thì tùy tính chất, mức '
                                                 'độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, phê '
                                                 'bình hoặc phải chịu một trong các hình thức kỷ luật sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ tương',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'}],
  'keywords': ['hình thức kỷ luật sinh viên',
               'Khiển trách',
               'Cảnh cáo',
               'Đình chỉ học tập',
               'Buộc thôi học',
               'Điều 9 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art9'],
  'expected_answer_points': ['Bốn hình thức tại điểm a–d khoản 1 Điều 9.',
                             'Có thể nhắc nhở/phê bình theo tính chất, mức độ, hậu quả.',
                             'Đình chỉ còn có mức theo thời gian án treo; đúng điều kiện từng hình thức.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không quên nhắc nhở/phê bình và thời hạn đình chỉ theo án treo. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_013',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Trình tự, thủ tục và hồ sơ xét thi hành kỷ luật sinh viên trong cơ sở giáo dục đại học được '
              'thực hiện như thế nào?',
  'ground_truth_answer': 'Khoản 1 Điều 10 Quy chế kèm Thông tư 10/2016/TT-BGDĐT: sinh viên tự kiểm điểm/tự '
                         'nhận hình thức; không chấp hành vẫn xét theo chứng cứ; chủ nhiệm lớp chủ trì họp '
                         'tập thể lớp đề nghị gửi khoa/đơn vị; khoa/đơn vị đề nghị Hội đồng; Hội đồng họp '
                         'với thành phần quy định, sinh viên đã được mời mà không đến không có lý do chính '
                         'đáng thì vẫn họp và xét thêm khuyết điểm; Hội đồng kiến nghị Thủ trưởng quyết định '
                         'bằng văn bản. Khoản 2 quy định hồ sơ: bản kiểm điểm nếu có, biên bản lớp, biên bản '
                         'khoa/đơn vị và tài liệu liên quan.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['trình tự xét kỷ luật sinh viên',
               'họp lớp sinh viên',
               'Hội đồng khen thưởng và kỷ luật',
               'bản tự kiểm điểm',
               'Điều 10 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Trình tự lớp → khoa/đơn vị → Hội đồng → Thủ trưởng quyết định.',
                             'Không kiểm điểm/vắng mặt có điều kiện vẫn xét theo quy định.',
                             'Hồ sơ đủ bốn nhóm tại khoản 2 Điều 10.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Trả lời đủ hồ sơ, không tự thêm thành phần cố vấn/khoa vào họp lớp. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_014',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Thủ trưởng cơ sở giáo dục đại học (Hiệu trưởng/Giám đốc) có thẩm quyền ra quyết định áp dụng '
              'những hình thức kỷ luật nào đối với sinh viên?',
  'ground_truth_answer': 'Theo điểm d khoản 1 Điều 10 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, Hội đồng kiến '
                         'nghị hình thức kỷ luật và đề nghị Thủ trưởng cơ sở giáo dục đại học ra quyết định '
                         'bằng văn bản. Các hình thức được quy định tại khoản 1 Điều 9 gồm khiển trách, cảnh '
                         'cáo, đình chỉ học tập có thời hạn và buộc thôi học. Khoản 2 Điều 9 yêu cầu từ cảnh '
                         'cáo trở lên lưu hồ sơ, thông báo gia đình; đình chỉ hoặc buộc thôi học còn phải '
                         'thông báo địa phương. Không phải mọi hình thức đều có cùng chế độ thông báo.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': 'd',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Hội đồng khen thưởng và kỷ luật sinh viên tổ chức họp để '
                                                 'xét kỷ luật, thành phần bao gồm: các thành viên của Hội '
                                                 'đồng, đại diện tập thể lớp sinh viên có sinh viên vi phạm '
                                                 'và sinh viên có hành vi vi phạm. Sinh viên vi phạm kỷ luật '
                                                 'đã được mời mà không đến dự (nếu không có lý do chính '
                                                 'đáng), không có bản tự kiểm điểm thì Hội đồng vẫn tiến '
                                                 'hành họp và xét thêm khuyết điểm thiếu ý thức tổ chức kỷ '
                                                 'luật. Hội đồng kiến nghị áp dụng hình thức kỷ luật,',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Những sinh viên có hành vi vi phạm thì tùy tính chất, '
                                                 'mức độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, '
                                                 'phê bình hoặc phải chịu một trong các hình thức kỷ luật '
                                                 'sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'}],
  'keywords': ['thẩm quyền kỷ luật sinh viên',
               'Thủ trưởng cơ sở giáo dục',
               'Hiệu trưởng ra quyết định',
               'Điều 10',
               'Điều 18 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art10',
                         'education_10_2016_tt_bgd_t_annex_10_art9'],
  'expected_answer_points': ['Thủ trưởng ra quyết định bằng văn bản theo đề nghị Hội đồng.',
                             'Bốn hình thức tại Điều 9.',
                             'Thông báo gia đình/địa phương phân biệt theo khoản 2 Điều 9.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không có khoản 5 Điều 10; nghĩa vụ thông báo kỷ luật có phân mức. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_015',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Quyết định xử lý kỷ luật sinh viên bằng hình thức Khiển trách và Cảnh cáo sẽ chấm dứt hiệu '
              'lực sau thời gian bao lâu nếu sinh viên không tái phạm?',
  'ground_truth_answer': 'Theo khoản 1 và khoản 2 Điều 11 Quy chế kèm Thông tư 10/2016/TT-BGDĐT: khiển trách '
                         'sau 03 tháng, cảnh cáo sau 06 tháng kể từ ngày có quyết định kỷ luật thì đương '
                         'nhiên chấm dứt hiệu lực nếu sinh viên không tái phạm hoặc không có vi phạm đến mức '
                         'phải xử lý kỷ luật. Sinh viên được hưởng quyền lợi kể từ ngày quyết định chấm dứt '
                         'hiệu lực.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với sinh viên bị kỷ luật khiển trách: sau 03 tháng kể '
                                                 'từ ngày có quyết định kỷ luật, nếu sinh viên không tái '
                                                 'phạm hoặc không có những vi phạm đến mức phải xử lý kỷ '
                                                 'luật thì đương nhiên được chấm dứt hiệu lực của quyết định '
                                                 'kỷ luật và được hưởng quyền lợi của sinh viên kể từ ngày '
                                                 'quyết định kỷ luật chấm dứt hiệu lực.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với sinh viên bị kỷ luật cảnh cáo: sau 06 tháng kể từ '
                                                 'ngày có quyết định kỷ luật, nếu sinh viên không tái phạm '
                                                 'hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì '
                                                 'đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật '
                                                 'và được hưởng quyền lợi của sinh viên kể từ ngày quyết '
                                                 'định kỷ luật chấm dứt hiệu lực.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'}],
  'keywords': ['chấm dứt hiệu lực kỷ luật',
               'khiển trách 6 tháng',
               'cảnh cáo 12 tháng',
               'Điều 11 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art11'],
  'expected_answer_points': ['Khiển trách: 03 tháng.',
                             'Cảnh cáo: 06 tháng.',
                             'Điều kiện không tái phạm/vi phạm đến mức kỷ luật; quyền lợi từ ngày hết hiệu '
                             'lực.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Sửa thời hạn khiển trách/cảnh cáo từ 6/12 thành 3/6 tháng theo corpus. '
                                   'Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_016',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Các danh hiệu thi đua và tiêu chuẩn khen thưởng cá nhân sinh viên vào cuối năm học, khóa học '
              'được quy định như thế nào theo Quy chế công tác học sinh, sinh viên (Thông tư '
              '10/2016/TT-BGDĐT)?',
  'ground_truth_answer': 'Theo điểm a khoản 2 Điều 7 Phụ lục Quy chế công tác sinh viên ban hành kèm theo '
                         'Thông tư 10/2016/TT-BGDĐT, thi đua, khen thưởng toàn diện, định kỳ đối với cá nhân '
                         'sinh viên được tiến hành vào cuối năm học, khóa học gồm 03 loại danh hiệu với tiêu '
                         'chuẩn cụ thể như sau:\n'
                         '1) Danh hiệu sinh viên Khá: Xếp loại học tập và rèn luyện từ khá trở lên;\n'
                         '2) Danh hiệu sinh viên Giỏi: Xếp loại học tập từ giỏi trở lên và xếp loại rèn '
                         'luyện từ tốt trở lên;\n'
                         '3) Danh hiệu sinh viên Xuất sắc: Kết quả học tập đạt từ 3,6 (thang điểm 4) hoặc từ '
                         '9,0 (thang điểm 10) trở lên và xếp loại rèn luyện xuất sắc.\n'
                         'Lưu ý: Không xét khen thưởng đối với sinh viên bị kỷ luật hoặc có điểm kết thúc '
                         'học phần trong năm học đó dưới mức trung bình.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 7,
                             'clause': 2,
                             'point': 'a',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với cá nhân:\n'
                                                 '- Danh hiệu cá nhân gồm 3 loại: Khá, Giỏi, Xuất sắc.\n'
                                                 '- Tiêu chuẩn xếp loại:\n'
                                                 '+ Đạt danh hiệu sinh viên Khá: xếp loại học tập và rèn '
                                                 'luyện từ khá trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Giỏi: xếp loại học tập từ giỏi '
                                                 'trở lên và xếp loại rèn luyện từ tốt trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Xuất sắc: kết quả học tập đạt từ '
                                                 '3,6 (thang Điểm 4) hoặc từ 9,0 (thang Điểm 10) trở lên và '
                                                 'xếp loại rèn luyện xuất sắc.\n'
                                                 '- Danh hiệu cá nhân được lưu',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-7'}],
  'keywords': ['danh hiệu sinh viên',
               'khen thưởng định kỳ',
               'sinh viên Khá Giỏi Xuất sắc',
               'tiêu chuẩn rèn luyện',
               'Điều 7 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art7'],
  'expected_answer_points': ['Danh hiệu cá nhân gồm 3 loại: Khá, Giỏi, Xuất sắc.',
                             'Tiêu chuẩn: Khá (học tập & rèn luyện từ khá trở lên); Giỏi (học tập giỏi, rèn '
                             'luyện tốt trở lên); Xuất sắc (GPA >=3.6 thang 4 và rèn luyện xuất sắc).',
                             'Không xét khen thưởng nếu sinh viên bị kỷ luật hoặc có điểm học phần dưới '
                             'trung bình.',
                             'Căn cứ Điều 7 Thông tư 10/2016/TT-BGDĐT.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu danh hiệu thi đua và tiêu '
                                   'chuẩn khen thưởng cá nhân sinh viên theo Điều 7 Thông tư 10/2016.'}},
 {'id': 'GD_017',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Quy định về quyền khiếu nại của cá nhân và tập thể sinh viên khi nhận thấy các hình thức khen '
              'thưởng hoặc kỷ luật không thỏa đáng được thực hiện như thế nào theo Thông tư '
              '10/2016/TT-BGDĐT?',
  'ground_truth_answer': 'Theo Điều 13 Phụ lục Quy chế công tác sinh viên ban hành kèm theo Thông tư '
                         '10/2016/TT-BGDĐT: Cá nhân và tập thể sinh viên nếu xét thấy các hình thức khen '
                         'thưởng và kỷ luật không thỏa đáng có quyền khiếu nại lên các phòng, ban chức năng '
                         'hoặc Thủ trưởng cơ sở giáo dục đại học (Hiệu trưởng/Giám đốc). Trường hợp cơ sở '
                         'giáo dục đại học đã xem xét lại mà vẫn chưa thỏa đáng, cá nhân hoặc tập thể sinh '
                         'viên có thể tiếp tục khiếu nại lên cấp có thẩm quyền theo quy định của pháp luật '
                         'về khiếu nại, tố cáo.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 13,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Điều 13. Quyền khiếu nại về khen thưởng, kỷ luật\n'
                                                 'Cá nhân và tập thể sinh viên nếu xét thấy các hình thức '
                                                 'khen thưởng và kỷ luật không thoả đáng có quyền khiếu nại '
                                                 'lên các phòng, ban chức năng hoặc Thủ trưởng cơ sở giáo '
                                                 'dục đại học; nếu cơ sở giáo dục đại học đã xem xét lại mà '
                                                 'chưa thoả đáng có thể khiếu nại lên cấp có thẩm quyền theo '
                                                 'quy định của pháp luật về khiếu nại, tố cáo.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-13'}],
  'keywords': ['quyền khiếu nại',
               'khen thưởng kỷ luật',
               'khiếu nại lên Hiệu trưởng',
               'Điều 13 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art13'],
  'expected_answer_points': ['Sinh viên có quyền khiếu nại lên phòng ban chức năng hoặc Thủ trưởng cơ sở '
                             'giáo dục đại học nếu thấy khen thưởng, kỷ luật chưa thỏa đáng.',
                             'Nếu nhà trường xem xét lại mà vẫn chưa thỏa đáng thì có quyền khiếu nại lên '
                             'cấp có thẩm quyền theo pháp luật khiếu nại, tố cáo.',
                             'Căn cứ Điều 13 Thông tư 10/2016/TT-BGDĐT.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Kiểm tra liên kết/trích dẫn tách biệt thẩm định pháp lý; xem '
                                   'docs/benchmark_150_legal_audit.json. Tra cứu quyền khiếu nại về khen '
                                   'thưởng và kỷ luật của sinh viên theo Điều 13 Thông tư 10/2016.'}},
 {'id': 'GD_018',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Trong bản Nghị định 81/2021/NĐ-CP thuộc corpus, Điều 15 quy định miễn học phí cho những nhóm '
              'người học đại học nào? Chỉ nêu nhóm, không suy rộng sang đối tượng ở bậc học khác.',
  'ground_truth_answer': 'Các nhóm liên quan đại học trong Điều 15 gồm: đối tượng theo Pháp lệnh Ưu đãi '
                         'người có công (khoản 1); sinh viên khuyết tật (khoản 2, không giới hạn chỉ '
                         'nặng/đặc biệt nặng); người 16–22 tuổi học đại học văn bằng thứ nhất thuộc diện '
                         'hưởng trợ cấp xã hội được dẫn ở khoản 3; hệ cử tuyển (khoản 10); người dân tộc '
                         'thiểu số có cha/mẹ/ông bà thuộc hộ nghèo hoặc cận nghèo theo khoản 12; sinh viên '
                         'chuyên ngành Mác-Lê nin và Tư tưởng Hồ Chí Minh (khoản 13); các chuyên ngành y tế '
                         'được liệt kê ở cơ sở công lập theo chỉ tiêu đặt hàng Nhà nước (khoản 14); người '
                         'dân tộc thiểu số rất ít người và địa bàn theo khoản 15; đối tượng chương trình/đề '
                         'án miễn học phí của Chính phủ (khoản 16). Những khoản chỉ áp dụng giáo dục nghề '
                         'nghiệp không tự mở rộng sang đại học. Đây là đọc bản văn trong corpus, chưa chứng '
                         'nhận chính sách tại ngày đánh giá.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 15,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Các đối tượng theo quy định tại Pháp lệnh Ưu đãi người '
                                                 'có công với cách mạng nếu đang theo học tại các cơ sở giáo '
                                                 'dục thuộc hệ thống giáo dục quốc dân.\n'
                                                 '2. Trẻ em học mẫu giáo và học sinh, sinh viên khuyết tật.\n'
                                                 '3. Trẻ em học mẫu giáo và học sinh dưới 16 tuổi không có '
                                                 'nguồn nuôi dưỡng và người từ 16 tuổi đến 22 tuổi đang học '
                                                 'phổ thông, giáo dục đại học văn bằng thứ nhất thuộc đối '
                                                 'tượng hưởng trợ cấp xã hội hàng tháng theo quy định tại '
                                                 'khoản 1',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-15'}],
  'keywords': ['miễn học phí 100%',
               'Điều 15 Nghị định 81/2021',
               'mồ côi cả cha mẹ',
               'người có công',
               'khuyết tật nặng',
               'dân tộc rất ít người'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art15_part1',
                         'education_81_2021_n_cp_art15_part2',
                         'education_81_2021_n_cp_art15_part3'],
  'expected_answer_points': ['Phân biệt đối tượng đại học với nhóm ở bậc học khác.',
                             'Các khoản 1, 2, 3, 10, 12, 13, 14, 15, 16 có điều kiện tương ứng.',
                             'Không giới hạn khoản 2 chỉ vào khuyết tật nặng.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Danh sách cũ thiếu nhóm và tự giới hạn mức độ khuyết tật; giới hạn vào '
                                   'các nhóm xác định trong Điều 15. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_019',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Những đối tượng sinh viên nào được giảm 70% hoặc 50% học phí theo quy định tại Nghị định '
              '81/2021/NĐ-CP?',
  'ground_truth_answer': 'Theo bản Điều 16 Nghị định 81/2021/NĐ-CP trong corpus, mức giảm 70% tại khoản 1 có '
                         'các nhóm ngành nghệ thuật truyền thống/đặc thù được liệt kê ở điểm a; nhóm chuyên '
                         'ngành nghệ thuật và nghề nặng nhọc tại điểm b (phần nghề nặng nhọc áp dụng giáo '
                         'dục nghề nghiệp); người dân tộc thiểu số ngoài nhóm rất ít người ở địa bàn được '
                         'quy định tại điểm c. Sinh viên thuộc nhóm con cán bộ, công chức, viên chức, công '
                         'nhân có cha/mẹ bị tai nạn lao động hoặc bệnh nghề nghiệp hưởng trợ cấp thường '
                         'xuyên được giảm 50% theo điểm a khoản 2. Điểm b khoản 2 về hộ cận nghèo chỉ nêu '
                         'các bậc mầm non/phổ thông/giáo dục thường xuyên tương ứng, không tự áp cho đại '
                         'học.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 16,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Các đối tượng được giảm 70% học phí gồm:\n'
                                                 'a) Học sinh, sinh viên học các ngành nghệ thuật truyền '
                                                 'thống và đặc thù trong các cơ sở giáo dục nghề nghiệp, cơ '
                                                 'sở giáo dục đại học công lập, tư thục có đào tạo về văn '
                                                 'hóa - nghệ thuật bao gồm: Nhạc công kịch hát dân tộc, nhạc '
                                                 'công truyền thống Huế, đờn ca tài tử Nam Bộ, diễn viên sân '
                                                 'khấu kịch hát, nghệ thuật biểu diễn dân ca, nghệ thuật ca '
                                                 'trù, nghệ thuật bài chòi, biểu diễn nhạc cụ truyền thống;\n'
                                                 'b)',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-16'}],
  'keywords': ['giảm học phí',
               'giảm 70% học phí',
               'giảm 50% học phí',
               'Điều 16 Nghị định 81/2021',
               'nghệ thuật truyền thống',
               'tai nạn lao động'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art16'],
  'expected_answer_points': ['70% đúng nhóm ngành/địa bàn và cấp đào tạo theo khoản 1.',
                             '50% cho sinh viên có cha/mẹ thuộc điều kiện tại điểm a khoản 2.',
                             'Không mở rộng nghề nặng nhọc hoặc hộ cận nghèo ngoài cấp đào tạo được nêu.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không mở rộng nhóm nghề nặng nhọc thuộc giáo dục nghề nghiệp sang mọi '
                                   'sinh viên đại học. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_020',
  'domain': 'giao_duc',
  'question_type': 'direct',
  'question': 'Chính sách cấp học bổng khuyến khích học tập cho học sinh, sinh viên được quy định như thế '
              'nào trong Luật Giáo dục 2019?',
  'ground_truth_answer': 'Khoản 1 Điều 85 Luật Giáo dục 2019 quy định chính sách học bổng khuyến khích học '
                         'tập cho học sinh có kết quả xuất sắc ở trường chuyên, năng khiếu theo Điều 62 và '
                         'người học có kết quả học tập, rèn luyện từ khá trở lên ở cơ sở giáo dục nghề '
                         'nghiệp/đại học. Học bổng chính sách dành cho hệ cử tuyển, trường dự bị đại học, '
                         'trường phổ thông dân tộc nội trú, người học ở cơ sở giáo dục nghề nghiệp dành cho '
                         'thương binh, người khuyết tật. Khoản 3 khuyến khích tổ chức/cá nhân cấp học bổng; '
                         'khoản 5 giao Chính phủ quy định chi tiết. Điều này không đủ xác định mức quỹ, chỉ '
                         'tiêu hay việc mỗi cá nhân chắc chắn nhận học bổng.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 85,
                             'clause': None,
                             'point': None,
                             'annex': None,
                             'supporting_quote': '1. Nhà nước có chính sách cấp học bổng khuyến khích học '
                                                 'tập cho học sinh đạt kết quả học tập xuất sắc ở trường '
                                                 'chuyên, trường năng khiếu quy định tại Điều 62 của Luật '
                                                 'này và người học có kết quả học tập, rèn luyện từ loại khá '
                                                 'trở lên ở cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại '
                                                 'học; cấp học bổng chính sách cho sinh viên hệ cử tuyển, '
                                                 'học sinh trường dự bị đại học, trường phổ thông dân tộc '
                                                 'nội trú, người học trong cơ sở giáo dục nghề nghiệp',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-85'}],
  'keywords': ['học bổng khuyến khích học tập',
               'kết quả học tập rèn luyện loại khá trở lên',
               'Điều 85 Luật Giáo dục 2019',
               'quỹ học bổng'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art85'],
  'expected_answer_points': ['Đối tượng học bổng khuyến khích học tập theo khoản 1.',
                             'Phân biệt nhóm học bổng chính sách.',
                             'Khoản 3 khuyến khích tài trợ, khoản 5 quy định chi tiết; không bịa quỹ 8%.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ quỹ 8%, chu kỳ xét và nhóm học bổng chính sách không được Điều 85 hỗ '
                                   'trợ. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_021',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Hoàng học năm hai, điểm trung bình tích lũy 1,15. Trong phạm vi khoản 1 Điều 4 Quy chế kèm '
              'Thông tư 10/2016/TT-BGDĐT, Hoàng có nghĩa vụ chấp hành quy chế đào tạo của trường không, và '
              'khoản này có tự ấn định việc buộc thôi học sau hai lần điểm thấp không?',
  'ground_truth_answer': 'Khoản 1 Điều 4 yêu cầu sinh viên chấp hành pháp luật và các quy chế, nội quy của '
                         'cơ sở giáo dục đại học. Khoản này không ấn định ngưỡng GPA hoặc số lần điểm thấp '
                         'để buộc thôi học. Vì vậy có thể xác định nghĩa vụ chấp hành, nhưng không được dùng '
                         'riêng khoản này để tự quyết định Hoàng phải thôi học sau hai lần điểm thấp.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 4,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Chấp hành chủ trương, đường lối của Đảng, chính sách, pháp '
                                                 'luật của Nhà nước, điều lệ trường đại học và các quy chế, '
                                                 'nội quy của cơ sở giáo dục đại học.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-4'}],
  'keywords': ['nghĩa vụ sinh viên', 'quy chế đào tạo', 'giới hạn căn cứ'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art4'],
  'expected_answer_points': ['Nghĩa vụ chấp hành quy chế theo khoản 1 Điều 4.',
                             'Khoản này không phải quy định ngưỡng GPA/số lần cảnh báo.',
                             'Không chốt hệ quả thôi học từ riêng điểm số.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không suy quyền buộc thôi học từ GPA/lần cảnh báo khi thiếu quy chế và '
                                   'corpus rút gọn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_022',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Tuấn đạt GPA 3,75, kết quả học tập được trường xếp Xuất sắc nhưng rèn luyện xếp Trung bình. '
              'Chỉ xét tiêu chí học tập và rèn luyện tại khoản 1 Điều 85 Luật Giáo dục 2019, Tuấn có đáp ứng '
              'ngưỡng của chính sách học bổng khuyến khích học tập không? Có thể lấy danh hiệu ở Điều 7 '
              'Thông tư 10/2016/TT-BGDĐT thay cho điều kiện học bổng không?',
  'ground_truth_answer': 'Tuấn chưa đáp ứng ngưỡng học tập và rèn luyện đều từ khá trở lên tại khoản 1 Điều '
                         '85 vì rèn luyện Trung bình. Điều 7 Quy chế kèm Thông tư 10/2016 quy định danh hiệu '
                         'khen thưởng, không thay cho điều kiện học bổng. Kết luận này chỉ đối chiếu tiêu '
                         'chí nêu tại Điều 85; corpus không đủ văn bản chi tiết để thẩm định toàn bộ quy '
                         'trình, quỹ, chỉ tiêu hay mọi căn cứ của quyết định cấp/từ chối học bổng.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 85,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Nhà nước có chính sách cấp học bổng khuyến khích học tập '
                                                 'cho học sinh đạt kết quả học tập xuất sắc ở trường chuyên, '
                                                 'trường năng khiếu quy định tại Điều 62 của Luật này và '
                                                 'người học có kết quả học tập, rèn luyện từ loại khá trở '
                                                 'lên ở cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học; '
                                                 'cấp học bổng chính sách cho sinh viên hệ cử tuyển, học '
                                                 'sinh trường dự bị đại học, trường phổ thông dân tộc nội '
                                                 'trú, người học trong cơ sở giáo dục nghề nghiệp dành',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-85'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 7,
                             'clause': 2,
                             'point': 'a',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với cá nhân:\n'
                                                 '- Danh hiệu cá nhân gồm 3 loại: Khá, Giỏi, Xuất sắc.\n'
                                                 '- Tiêu chuẩn xếp loại:\n'
                                                 '+ Đạt danh hiệu sinh viên Khá: xếp loại học tập và rèn '
                                                 'luyện từ khá trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Giỏi: xếp loại học tập từ giỏi '
                                                 'trở lên và xếp loại rèn luyện từ tốt trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Xuất sắc: kết quả học tập đạt từ '
                                                 '3,6 (thang Điểm 4) hoặc từ 9,0 (thang Điểm 10) trở lên và '
                                                 'xếp loại rèn luyện xuất sắc.\n'
                                                 '- Danh hiệu cá nhân được lưu',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-7'}],
  'keywords': ['học bổng khuyến khích',
               'GPA xuất sắc',
               'rèn luyện trung bình',
               'tiêu chuẩn kép',
               'Điều 85 Luật Giáo dục',
               'Điều 7 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art85', 'education_10_2016_tt_bgd_t_annex_10_art7'],
  'expected_answer_points': ['Rèn luyện Trung bình không đạt từ khá tại khoản 1 Điều 85.',
                             'Danh hiệu Điều 7 khác điều kiện học bổng.',
                             'Không chứng nhận toàn bộ quyết định hoặc quy trình học bổng.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Phân biệt tiêu chí chính sách học bổng Điều 85 với danh hiệu Điều 7; '
                                   'không kết luận toàn bộ quyết định. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_023',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Trong học kỳ 1, sinh viên Khánh đạt kết quả học tập xếp loại Giỏi (GPA 3.4) và kết quả rèn '
              'luyện xếp loại Tốt. Tuy nhiên, trong kỳ thi học phần giữa kỳ, Khánh bị xử lý kỷ luật bằng '
              'hình thức Khiển trách do mang tài liệu vào phòng thi. Quyết định khiển trách còn đang thi '
              'hành tại thời điểm xét cuối năm. Khánh có được đưa vào danh sách xét khen thưởng danh hiệu '
              'sinh viên Giỏi cuối năm không?',
  'ground_truth_answer': 'Sinh viên Khánh không được xét khen thưởng danh hiệu sinh viên Giỏi. Căn cứ điểm a '
                         'khoản 2 Điều 7 Phụ lục Quy chế công tác sinh viên ban hành kèm theo Thông tư '
                         '10/2016/TT-BGDĐT quy định về tiêu chuẩn xét khen thưởng danh hiệu thi đua cá nhân: '
                         "'Không xét khen thưởng đối với sinh viên bị kỷ luật hoặc có Điểm kết thúc học phần "
                         "trong năm học đó dưới mức trung bình'. Do Khánh đã bị xử lý kỷ luật bằng hình thức "
                         'Khiển trách (theo Điều 9 Thông tư 10/2016/TT-BGDĐT), Khánh thuộc trường hợp bị '
                         'loại trừ, không được xét khen thưởng danh hiệu thi đua dù có kết quả học tập và '
                         'rèn luyện đạt tiêu chuẩn. Kết luận chỉ về danh hiệu được hỏi, không áp dụng đồng '
                         'loạt cho mọi học bổng hoặc quyền học tập.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 7,
                             'clause': 2,
                             'point': 'a',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với cá nhân:\n'
                                                 '- Danh hiệu cá nhân gồm 3 loại: Khá, Giỏi, Xuất sắc.\n'
                                                 '- Tiêu chuẩn xếp loại:\n'
                                                 '+ Đạt danh hiệu sinh viên Khá: xếp loại học tập và rèn '
                                                 'luyện từ khá trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Giỏi: xếp loại học tập từ giỏi '
                                                 'trở lên và xếp loại rèn luyện từ tốt trở lên;\n'
                                                 '+ Đạt danh hiệu sinh viên Xuất sắc: kết quả học tập đạt từ '
                                                 '3,6 (thang Điểm 4) hoặc từ 9,0 (thang Điểm 10) trở lên và '
                                                 'xếp loại rèn luyện xuất sắc.\n'
                                                 '- Danh hiệu cá nhân được lưu',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-7'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': 1,
                             'point': 'a',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Khiển trách: áp dụng đối với sinh viên có hành vi vi phạm '
                                                 'lần đầu nhưng ở mức độ nhẹ;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'}],
  'keywords': ['kỷ luật khiển trách',
               'không xét khen thưởng sinh viên',
               'danh hiệu sinh viên Giỏi',
               'Điều 7 Thông tư 10/2016',
               'Điều 9 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art7',
                         'education_10_2016_tt_bgd_t_annex_10_art9'],
  'expected_answer_points': ['Khẳng định sinh viên Khánh không được xét khen thưởng danh hiệu sinh viên '
                             'Giỏi.',
                             'Căn cứ điểm a khoản 2 Điều 7 Thông tư 10/2016/TT-BGDĐT: sinh viên bị kỷ luật '
                             'không được xét khen thưởng danh hiệu thi đua.',
                             'Căn cứ Điều 9 Thông tư 10/2016 về hình thức kỷ luật Khiển trách.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Xác định kỷ luật trong năm xét, không trộn học bổng/quyền lợi khác. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_024',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Phong bị phát hiện nhờ người khác thi hộ lần đầu. Theo khoản 2 Điều 6 và Điều 9 Quy chế kèm '
              'Thông tư 10/2016/TT-BGDĐT trong corpus, đây có phải hành vi cấm và có thể tự ấn định đình chỉ '
              'đúng 01 năm chỉ từ hai điều này không?',
  'ground_truth_answer': 'Nhờ người khác thi hộ là hành vi bị cấm tại khoản 2 Điều 6. Điều 9 yêu cầu xét '
                         'tính chất, mức độ, hậu quả và tại khoản 3 dẫn tới Phụ lục khung xử lý. Hai điều '
                         'được trích chưa đủ tự ấn định lần đầu luôn đình chỉ đúng 01 năm; corpus không chứa '
                         'bảng khung cụ thể cho hành vi này. Cần bảng khung và trình tự xử lý tương ứng '
                         'trước khi kết luận mức kỷ luật.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 6,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Gian lận trong học tập, kiểm tra, thi cử như: quay cóp, '
                                                 'mang tài liệu vào phòng thi, xin điểm; học, thi, thực tập, '
                                                 'trực hộ người khác hoặc nhờ người khác học, thi, thực tập, '
                                                 'trực hộ; sao chép, nhờ hoặc làm hộ tiểu luận, đồ án, khóa '
                                                 'luận tốt nghiệp; tổ chức hoặc tham gia tổ chức thi hộ hoặc '
                                                 'các hành vi gian lận khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-6'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Những sinh viên có hành vi vi phạm thì tùy tính chất, '
                                                 'mức độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, '
                                                 'phê bình hoặc phải chịu một trong các hình thức kỷ luật '
                                                 'sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'}],
  'keywords': ['nhờ người thi hộ',
               'thi hộ lần đầu',
               'đình chỉ học tập 1 năm',
               'Điều 6',
               'Điều 9 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art6',
                         'education_10_2016_tt_bgd_t_annex_10_art9'],
  'expected_answer_points': ['Nhờ thi hộ bị khoản 2 Điều 6 cấm.',
                             'Xử lý tùy tính chất/mức độ/hậu quả và khung được khoản 3 Điều 9 dẫn.',
                             'Không tự chốt 01 năm khi corpus thiếu bảng khung.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không có bảng khung thi hộ trong corpus; chỉ hỏi hành vi cấm và cơ chế '
                                   'xét, không bịa mức 01 năm. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_025',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Sinh viên Huy bị nghi ngờ tham gia đánh bạc trong ký túc xá. Hiệu trưởng nhà trường lập tức '
              'ký quyết định kỷ luật đình chỉ học tập 1 năm đối với Huy mà không thông báo cho tập thể lớp '
              'họp kiểm điểm và không triệu tập Hội đồng khen thưởng và kỷ luật sinh viên. Huy có quyền '
              'khiếu nại quyết định kỷ luật này không và căn cứ vào đâu?',
  'ground_truth_answer': 'Huy có quyền khiếu nại về hình thức kỷ luật không thỏa đáng theo Điều 13 Quy chế '
                         'kèm Thông tư 10/2016/TT-BGDĐT: đến phòng/ban chức năng hoặc Thủ trưởng cơ sở giáo '
                         'dục; sau khi cơ sở xem xét lại vẫn chưa thỏa đáng có thể khiếu nại cấp có thẩm '
                         'quyền theo pháp luật khiếu nại, tố cáo. Điều 10 quy định việc kiểm điểm, họp lớp, '
                         'khoa/đơn vị đề nghị Hội đồng, Hội đồng họp và đề nghị Thủ trưởng ra quyết định '
                         'bằng văn bản; đề bài bỏ các bước này nên không phù hợp trình tự được dẫn. Điều 13 '
                         'không tự xác định thời hạn, đích danh Bộ hoặc quyền khởi kiện vụ án cụ thể.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc đơn',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 13,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Điều 13. Quyền khiếu nại về khen thưởng, kỷ luật\n'
                                                 'Cá nhân và tập thể sinh viên nếu xét thấy các hình thức '
                                                 'khen thưởng và kỷ luật không thoả đáng có quyền khiếu nại '
                                                 'lên các phòng, ban chức năng hoặc Thủ trưởng cơ sở giáo '
                                                 'dục đại học; nếu cơ sở giáo dục đại học đã xem xét lại mà '
                                                 'chưa thoả đáng có thể khiếu nại lên cấp có thẩm quyền theo '
                                                 'quy định của pháp luật về khiếu nại, tố cáo.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-13'}],
  'keywords': ['khiếu nại quyết định kỷ luật',
               'vi phạm trình tự thủ tục',
               'không qua hội đồng kỷ luật',
               'Điều 10',
               'Điều 13 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art10',
                         'education_10_2016_tt_bgd_t_annex_10_art13'],
  'expected_answer_points': ['Có quyền khiếu nại đúng phạm vi Điều 13.',
                             'Trình tự Điều 10 bị bỏ qua.',
                             'Không tự thêm thời hạn, cơ quan cụ thể hoặc quyền khởi kiện.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không gán khoản 6 Điều 5, cơ quan Bộ và quyền khởi kiện khi nguồn không '
                                   'quy định. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_026',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Bạn A là sinh viên người dân tộc Tày, có hộ khẩu thường trú tại xã khu vực III (xã đặc biệt '
              'khó khăn vùng dân tộc và miền núi) đang theo học đại học chính quy tại trường đại học công '
              'lập. Trong snapshot năm học 2024–2025 theo bản Nghị định 81/2021/NĐ-CP trong corpus, đề bài '
              'xác định A thuộc nhóm dân tộc thiểu số ngoài nhóm rất ít người, địa bàn đã được cơ quan có '
              'thẩm quyền phân loại, và không thuộc nhóm miễn học phí riêng. Bạn A có thuộc diện được miễn '
              'hay giảm học phí không và mức giảm là bao nhiêu phần trăm?',
  'ground_truth_answer': 'Bạn A thuộc đối tượng được giảm 70% học phí theo quy định tại điểm c khoản 1 Điều '
                         "16 Nghị định 81/2021/NĐ-CP. Cụ thể, điểm c khoản 1 Điều 16 quy định: 'Học sinh, "
                         'sinh viên là người dân tộc thiểu số (ngoài đối tượng dân tộc thiểu số rất ít '
                         'người) ở thôn/bản đặc biệt khó khăn, xã khu vực III vùng dân tộc và miền núi, xã '
                         'đặc biệt khó khăn vùng bãi ngang ven biển, hải đảo theo quy định của cơ quan có '
                         "thẩm quyền' thuộc đối tượng được giảm 70% học phí. Vì bạn A là người dân tộc Tày "
                         '(dân tộc thiểu số thông thường, không phải dân tộc rất ít người) và thường trú tại '
                         'xã khu vực III, bạn A được hưởng chính sách giảm 70% học phí tại trường đại học.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 16,
                             'clause': 1,
                             'point': 'c',
                             'annex': None,
                             'supporting_quote': 'Trẻ em học mẫu giáo và học sinh, sinh viên là người dân '
                                                 'tộc thiểu số (ngoài đối tượng dân tộc thiểu số rất ít '
                                                 'người) ở thôn/bản đặc biệt khó khăn, xã khu vực III vùng '
                                                 'dân tộc và miền núi, xã đặc biệt khó khăn vùng bãi ngang '
                                                 'ven biển hải đảo theo quy định của cơ quan có thẩm quyền.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-16'}],
  'keywords': ['giảm 70% học phí',
               'dân tộc thiểu số xã khu vực III',
               'dân tộc Tày',
               'Điều 16 Nghị định 81/2021'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art16'],
  'expected_answer_points': ['Theo giả định nhóm đối tượng và địa bàn đã xác nhận, giảm 70% tại điểm c khoản '
                             '1 Điều 16.',
                             'Không thuộc nhóm miễn riêng theo giả định, không suy từ dân tộc Tày là loại '
                             'trừ mọi căn cứ miễn khác.',
                             'Không tự thêm yêu cầu hồ sơ chưa được nguồn Điều 16 quy định.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bổ sung không thuộc nhóm miễn riêng và xác định snapshot chính sách. '
                                   'Không tự thêm hồ sơ giấy khai sinh; đề bài xác định phân loại đối '
                                   'tượng/địa bàn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_027',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Trong snapshot năm học 2024–2025 theo bản Nghị định 81/2021/NĐ-CP trong corpus, Linh 19 tuổi, '
              'đang học đại học văn bằng thứ nhất, được cơ quan có thẩm quyền xác nhận thuộc diện hưởng trợ '
              'cấp xã hội hằng tháng nêu tại khoản 3 Điều 15. Linh có thuộc nhóm miễn học phí theo khoản này '
              'không?',
  'ground_truth_answer': 'Có. Khoản 3 Điều 15 nêu người từ 16 đến 22 tuổi đang học đại học văn bằng thứ nhất '
                         'thuộc đối tượng hưởng trợ cấp xã hội hằng tháng theo quy định được dẫn. Linh đáp '
                         'ứng các điều kiện đề bài đã xác nhận nên thuộc nhóm miễn học phí trong bản văn '
                         'này. Không suy tiếp rằng Linh được học bổng chính sách hoặc một mức hỗ trợ chi phí '
                         'học tập cụ thể.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 15,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trẻ em học mẫu giáo và học sinh dưới 16 tuổi không có '
                                                 'nguồn nuôi dưỡng và người từ 16 tuổi đến 22 tuổi đang học '
                                                 'phổ thông, giáo dục đại học văn bằng thứ nhất thuộc đối '
                                                 'tượng hưởng trợ cấp xã hội hàng tháng theo quy định tại '
                                                 'khoản 1 và khoản 2 Điều 5 Nghị định số 20/2021/NĐ-CP ngày '
                                                 '15 tháng 3 năm 2021 của Chính phủ về chính sách trợ giúp '
                                                 'xã hội đối với đối tượng bảo trợ xã hội. Người học các '
                                                 'trình độ trung cấp, cao đẳng mồ côi cả cha lẫn mẹ,',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-15'}],
  'keywords': ['miễn học phí mồ côi cả cha mẹ',
               '16 đến 22 tuổi',
               'văn bằng 1',
               'Điều 15 Nghị định 81/2021',
               'Điều 85 Luật Giáo dục'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art15_part1'],
  'expected_answer_points': ['19 tuổi thuộc khoảng 16–22.',
                             'Đại học văn bằng thứ nhất, diện trợ cấp đã xác nhận.',
                             'Chỉ kết luận nhóm miễn theo bản văn; không thêm học bổng/chế độ khác.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Thu hẹp về miễn học phí, bổ sung diện trợ cấp được dẫn; không tự gán học '
                                   'bổng chính sách. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_028',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Minh tích lũy đủ số tín chỉ của chương trình 4 năm sau 3 năm. Phòng đào tạo nói pháp luật '
              'không ghi nhận quyền học rút ngắn thời gian. Đối chiếu khoản 3 Điều 83 Luật Giáo dục 2019, '
              'phát biểu này có phù hợp không; quyền đó có đồng nghĩa Minh đương nhiên được cấp bằng ngay '
              'không?',
  'ground_truth_answer': 'Không phù hợp: khoản 3 Điều 83 ghi nhận quyền học vượt, học rút ngắn thời gian '
                         'thực hiện chương trình theo quy định. Tuy nhiên khoản 5 Điều 83 gắn việc cấp văn '
                         'bằng với hoàn thành chương trình và các yêu cầu theo quy định. Vì vậy quyền học '
                         'rút ngắn không tự chứng minh Minh đã đáp ứng mọi điều kiện tốt nghiệp hoặc phải '
                         'được cấp bằng ngay; cần điều kiện, quy chế cụ thể mà câu hỏi chưa cho.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 83,
                             'clause': 3,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Được học vượt lớp, học rút ngắn thời gian thực hiện chương '
                                                 'trình, học ở độ tuổi cao hơn tuổi quy định, học kéo dài '
                                                 'thời gian, học lưu ban, được tạo điều kiện để học các '
                                                 'chương trình giáo dục theo quy định của pháp luật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-83'},
                            {'law_id': '43/2019/QH14',
                             'article_number': 83,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Được cấp văn bằng, chứng chỉ, xác nhận sau khi tốt nghiệp '
                                                 'cấp học, trình độ đào tạo và hoàn thành chương trình giáo '
                                                 'dục theo quy định.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-83'}],
  'keywords': ['tốt nghiệp sớm',
               'học rút ngắn thời gian',
               'đào tạo tín chỉ',
               'Điều 83 Luật Giáo dục 2019',
               'Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art83'],
  'expected_answer_points': ['Có quyền học rút ngắn theo khoản 3 Điều 83.',
                             'Không đồng nghĩa tự động cấp bằng; khoản 5 có điều kiện.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không coi đủ tín chỉ tự động đủ tốt nghiệp; chỉ kiểm tra quyền học rút '
                                   'ngắn có nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_029',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Hạnh muốn rút môn Toán rời rạc nhưng chưa được trường phổ biến quy chế rút học phần và cách '
              'ghi kết quả. Theo khoản 2 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, Hạnh có quyền được '
              'cung cấp loại thông tin nào trước khi quyết định?',
  'ground_truth_answer': 'Hạnh được phổ biến nội quy, quy chế đào tạo, rèn luyện và được cung cấp đầy đủ '
                         'thông tin cá nhân về học tập theo khoản 2 Điều 5. Có thể yêu cầu trường cung cấp '
                         'quy chế rút học phần và thông tin liên quan kết quả của mình. Quyền được thông tin '
                         'này không tự chứng minh rút môn sẽ không bị điểm F.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được tôn trọng và đối xử bình đẳng; được cung cấp đầy đủ '
                                                 'thông tin cá nhân về việc học tập, rèn luyện theo quy định '
                                                 'của cơ sở giáo dục đại học; được phổ biến nội quy, quy chế '
                                                 'về đào tạo, rèn luyện và các chế độ, chính sách của Nhà '
                                                 'nước có liên quan đến sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['rút học phần', 'quyền được thông tin', 'quy chế đào tạo'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part1'],
  'expected_answer_points': ['Quyền được phổ biến quy chế đào tạo và thông tin học tập.',
                             'Yêu cầu thông tin trước khi rút; không suy miễn điểm F.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không có căn cứ miễn điểm F khi rút học phần; chuyển sang yêu cầu thông '
                                   'tin quy chế cùng tình huống. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_030',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Dũng bị kỷ luật khiển trách ngày 01/09/2023. Đến ngày 01/01/2024 Dũng không tái phạm và không '
              'có vi phạm khác đến mức xử lý kỷ luật. Theo khoản 1 Điều 11 Quy chế kèm Thông tư '
              '10/2016/TT-BGDĐT, quyết định khiển trách còn hiệu lực không?',
  'ground_truth_answer': 'Không. Khoản 1 Điều 11 quy định sau 03 tháng kể từ ngày có quyết định khiển trách, '
                         'nếu không tái phạm hoặc không có vi phạm đến mức xử lý kỷ luật thì quyết định '
                         'đương nhiên chấm dứt hiệu lực. Từ 01/09/2023 đến 01/01/2024 đã qua 04 tháng và đề '
                         'bài đáp ứng điều kiện, nên quyết định đã chấm dứt hiệu lực.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với sinh viên bị kỷ luật khiển trách: sau 03 tháng kể '
                                                 'từ ngày có quyết định kỷ luật, nếu sinh viên không tái '
                                                 'phạm hoặc không có những vi phạm đến mức phải xử lý kỷ '
                                                 'luật thì đương nhiên được chấm dứt hiệu lực của quyết định '
                                                 'kỷ luật và được hưởng quyền lợi của sinh viên kể từ ngày '
                                                 'quyết định kỷ luật chấm dứt hiệu lực.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'}],
  'keywords': ['khiển trách', '03 tháng', 'chấm dứt hiệu lực'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art11'],
  'expected_answer_points': ['Khiển trách 03 tháng và điều kiện không tái phạm.',
                             'Đã qua 04 tháng nên chấm dứt hiệu lực.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Điểm GPA không đủ loại trừ mọi tiêu chí cảnh báo; thay tình huống chấm '
                                   'dứt khiển trách có đủ dữ kiện. Xem '
                                   'docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_031',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Quang không đồng ý việc trường từ chối cung cấp quy chế thi lại và muốn đề đạt nguyện vọng về '
              'quyền học tập. Theo khoản 5 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, Quang có thể trực '
              'tiếp hoặc qua ai để kiến nghị và gửi khiếu nại đến đâu?',
  'ground_truth_answer': 'Quang được trực tiếp hoặc thông qua đại diện hợp pháp kiến nghị các giải pháp xây '
                         'dựng, phát triển cơ sở; được đề đạt nguyện vọng và khiếu nại lên Thủ trưởng cơ sở '
                         'giáo dục đại học giải quyết vấn đề liên quan quyền, lợi ích chính đáng theo khoản '
                         '5 Điều 5. Điều này không tự buộc trường phải tổ chức thi lại lần hai.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 5,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được góp ý kiến, tham gia quản lý và giám sát hoạt động '
                                                 'giáo dục và các điều kiện đảm bảo chất lượng giáo dục; '
                                                 'trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến '
                                                 'nghị các giải pháp góp phần xây dựng và phát triển cơ sở '
                                                 'giáo dục đại học; đề đạt nguyện vọng và khiếu nại lên Thủ '
                                                 'trưởng cơ sở giáo dục đại học giải quyết các vấn đề có '
                                                 'liên quan đến quyền, lợi ích chính đáng của sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['kiến nghị', 'quyền sinh viên', 'Thủ trưởng'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Trực tiếp hoặc đại diện hợp pháp để kiến nghị.',
                             'Đề đạt/khiếu nại lên Thủ trưởng về quyền lợi chính đáng.',
                             'Không đồng nhất quyền kiến nghị với quyền đương nhiên thi lại.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus không có chế độ thi lại/học lại; thay bằng quyền kiến nghị cụ thể '
                                   'có nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_032',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Sinh viên Nam bị Hiệu trưởng ký quyết định kỷ luật Cảnh cáo vào ngày 15/01/2023 do vi phạm '
              'nội quy ký túc xá. Trong suốt thời gian từ ngày 15/01/2023 đến tháng 03/2024 (sau 14 tháng), '
              'Nam phấn đấu rèn luyện tốt và không tái phạm khuyết điểm. Đến tháng 03/2024, khi Nam làm hồ '
              'sơ đề nghị công nhận tốt nghiệp, phòng công tác sinh viên nói Nam vẫn còn án kỷ luật nên chưa '
              'cho tốt nghiệp. Ý kiến của phòng công tác sinh viên có đúng không?',
  'ground_truth_answer': 'Lý do còn hiệu lực cảnh cáo không phù hợp khoản 2 Điều 11 Quy chế kèm Thông tư '
                         '10/2016/TT-BGDĐT. Cảnh cáo đương nhiên chấm dứt sau 06 tháng nếu không tái phạm '
                         'hoặc có vi phạm đến mức xử lý kỷ luật. Quyết định ngày 15/01/2023, theo dữ kiện '
                         'không tái phạm, đã chấm dứt hiệu lực từ 15/07/2023; đến tháng 03/2024 không thể '
                         'viện quyết định này là còn hiệu lực. Kết luận không xác nhận các điều kiện tốt '
                         'nghiệp khác.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với sinh viên bị kỷ luật cảnh cáo: sau 06 tháng kể từ '
                                                 'ngày có quyết định kỷ luật, nếu sinh viên không tái phạm '
                                                 'hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì '
                                                 'đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật '
                                                 'và được hưởng quyền lợi của sinh viên kể từ ngày quyết '
                                                 'định kỷ luật chấm dứt hiệu lực.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'}],
  'keywords': ['cảnh cáo hết hiệu lực sau 12 tháng',
               'đương nhiên chấm dứt kỷ luật',
               'xét tốt nghiệp',
               'Điều 11 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art11'],
  'expected_answer_points': ['Cảnh cáo 06 tháng.',
                             '15/01/2023 → 15/07/2023, với điều kiện đã cho.',
                             'Tháng 03/2024 không còn hiệu lực; không xác nhận mọi điều kiện tốt nghiệp.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Cảnh cáo chấm dứt sau 06 tháng; không xác nhận đủ mọi điều kiện tốt '
                                   'nghiệp. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_033',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Sinh viên Kiên đã hoàn thành toàn bộ chương trình đào tạo đại học, hoàn thành học phí và đủ '
              'điều kiện nhận bằng tốt nghiệp. Tuy nhiên, ban cán sự lớp và khoa giữ bằng tốt nghiệp của '
              'Kiên với lý do Kiên chưa đóng 300.000 đồng tiền quỹ hội sinh viên và quỹ tri ân thầy cô tự '
              'nguyện do lớp tự quy định. Việc giữ bằng tốt nghiệp của Kiên có đúng luật không?',
  'ground_truth_answer': 'Theo khoản 5 Điều 83 Luật Giáo dục 2019 và khoản 7 Điều 5 Quy chế kèm Thông tư '
                         '10/2016/TT-BGDĐT, người hoàn thành chương trình, đủ điều kiện được cấp văn bằng và '
                         'giấy tờ liên quan. Khoản 6 Điều 22 Luật Giáo dục cấm lợi dụng tài trợ/ủng hộ giáo '
                         'dục để ép đóng góp. Đề bài xác định đã đủ điều kiện, khoản quỹ là tự nguyện, nên '
                         'việc giữ bằng để ép đóng không được các căn cứ này hỗ trợ. Kiên có thể khiếu nại '
                         'lên Thủ trưởng cơ sở theo khoản 5 Điều 5; không xác định thêm thủ tục thanh tra '
                         'hoặc chế tài ngoài nguồn.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 83,
                             'clause': 5,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Được cấp văn bằng, chứng chỉ, xác nhận sau khi tốt nghiệp '
                                                 'cấp học, trình độ đào tạo và hoàn thành chương trình giáo '
                                                 'dục theo quy định.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-83'},
                            {'law_id': '43/2019/QH14',
                             'article_number': 22,
                             'clause': 6,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp '
                                                 'tiền hoặc hiện vật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-I::ART-22'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 7,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Sinh viên đủ điều kiện công nhận tốt nghiệp được cấp bằng '
                                                 'tốt nghiệp, chứng chỉ, bảng điểm học tập và rèn luyện, các '
                                                 'giấy tờ liên quan và giải quyết các thủ tục hành chính '
                                                 'khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 5,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được góp ý kiến, tham gia quản lý và giám sát hoạt động '
                                                 'giáo dục và các điều kiện đảm bảo chất lượng giáo dục; '
                                                 'trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến '
                                                 'nghị các giải pháp góp phần xây dựng và phát triển cơ sở '
                                                 'giáo dục đại học; đề đạt nguyện vọng và khiếu nại lên Thủ '
                                                 'trưởng cơ sở giáo dục đại học giải quyết các vấn đề có '
                                                 'liên quan đến quyền, lợi ích chính đáng của sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['giữ bằng tốt nghiệp',
               'quỹ tự nguyện',
               'Điều 83 Luật Giáo dục 2019',
               'Điều 22',
               'trái pháp luật'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art83',
                         'education_43_2019_qh14_art22',
                         'education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Khẳng định hành vi giữ bằng tốt nghiệp là trái pháp luật.',
                             'Căn cứ Điều 83 Luật Giáo dục 2019: sinh viên đủ điều kiện có quyền được cấp '
                             'bằng tốt nghiệp.',
                             'Căn cứ Điều 22: cấm ép buộc đóng góp tiền tự nguyện; quỹ hội không phải nghĩa '
                             'vụ bắt buộc để giữ bằng.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Giới hạn quyền văn bằng và cấm ép đóng góp; thêm quyền khiếu nại đúng '
                                   'nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_034',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Do có hành vi gây mất trật tự và cãi vã với cán bộ coi thi, Trưởng khoa Kinh tế đã ký và ban '
              'hành quyết định kỷ luật đình chỉ học tập 01 học kỳ đối với sinh viên Phúc. Quyết định kỷ luật '
              'do Trưởng khoa ban hành có đúng thẩm quyền theo Quy chế công tác học sinh, sinh viên (Thông '
              'tư 10/2016/TT-BGDĐT) không?',
  'ground_truth_answer': 'Theo điểm d khoản 1 Điều 10 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, Hội đồng kiến '
                         'nghị hình thức và đề nghị Thủ trưởng cơ sở giáo dục đại học ra quyết định kỷ luật '
                         'bằng văn bản. Khoa/đơn vị phụ trách xem xét, đề nghị Hội đồng theo điểm c. Đề bài '
                         'mô tả Trưởng khoa tự ban hành quyết định độc lập, nên không đúng thẩm quyền/trình '
                         'tự được quy định tại các điểm này. Nguồn được dẫn không quy định quyết định đương '
                         'nhiên vô hiệu; không tự gán hệ quả đó.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': 'c',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Khoa hoặc đơn vị phụ trách công tác sinh viên xem xét, đề '
                                                 'nghị Hội đồng khen thưởng và kỷ luật sinh viên của cơ sở '
                                                 'giáo dục đại học;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': 'd',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Hội đồng khen thưởng và kỷ luật sinh viên tổ chức họp để '
                                                 'xét kỷ luật, thành phần bao gồm: các thành viên của Hội '
                                                 'đồng, đại diện tập thể lớp sinh viên có sinh viên vi phạm '
                                                 'và sinh viên có hành vi vi phạm. Sinh viên vi phạm kỷ luật '
                                                 'đã được mời mà không đến dự (nếu không có lý do chính '
                                                 'đáng), không có bản tự kiểm điểm thì Hội đồng vẫn tiến '
                                                 'hành họp và xét thêm khuyết điểm thiếu ý thức tổ chức kỷ '
                                                 'luật. Hội đồng kiến nghị áp dụng hình thức kỷ luật,',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['Trưởng khoa kỷ luật đình chỉ học tập',
               'sai thẩm quyền',
               'thẩm quyền Hiệu trưởng',
               'Điều 10 Thông tư 10/2016',
               'Điều 18 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Khoa đề nghị Hội đồng.',
                             'Hội đồng kiến nghị, Thủ trưởng ra quyết định bằng văn bản.',
                             'Trưởng khoa tự quyết không đúng vai trò được dẫn; không kết luận đương nhiên '
                             'vô hiệu.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Thẩm quyền tại điểm d khoản 1 Điều 10, không phải khoản 2/Điều 18; bỏ vô '
                                   'hiệu. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_035',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Ngân thấy điểm học phần có dấu hiệu cộng nhầm và muốn đề đạt nguyện vọng, khiếu nại về quyền '
              'lợi học tập. Theo khoản 5 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, Ngân có quyền gửi đến '
              'ai? Khoản này có tự quy định thời hạn và kết quả phúc khảo không?',
  'ground_truth_answer': 'Khoản 5 Điều 5 cho sinh viên đề đạt nguyện vọng và khiếu nại lên Thủ trưởng cơ sở '
                         'giáo dục đại học để giải quyết vấn đề liên quan quyền, lợi ích chính đáng. Ngân có '
                         'quyền sử dụng kênh này về điểm học tập. Khoản này không tự quy định thời hạn, quy '
                         'trình chấm phúc khảo hoặc bảo đảm điểm phải thay đổi; cần quy chế đánh giá cụ thể '
                         'ngoài phần căn cứ hiện có.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 5,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được góp ý kiến, tham gia quản lý và giám sát hoạt động '
                                                 'giáo dục và các điều kiện đảm bảo chất lượng giáo dục; '
                                                 'trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến '
                                                 'nghị các giải pháp góp phần xây dựng và phát triển cơ sở '
                                                 'giáo dục đại học; đề đạt nguyện vọng và khiếu nại lên Thủ '
                                                 'trưởng cơ sở giáo dục đại học giải quyết các vấn đề có '
                                                 'liên quan đến quyền, lợi ích chính đáng của sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['phúc khảo bài thi',
               'quyền khiếu nại điểm số',
               'cộng nhầm điểm',
               'Điều 5 Thông tư 10/2016',
               'Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Gửi Thủ trưởng theo khoản 5 Điều 5.',
                             'Không tự xác định quy trình/thời hạn hoặc kết quả phúc khảo.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không gán quyền phúc khảo/quy trình vào Điều 13 chỉ nói khen thưởng-kỷ '
                                   'luật. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_036',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Trong snapshot năm học 2024–2025 theo bản Nghị định 81/2021/NĐ-CP thuộc corpus, Cúc là sinh '
              'viên có giấy xác nhận khuyết tật. Trường nói chỉ vì tự chủ tài chính nên Cúc chỉ thuộc nhóm '
              'giảm 50%, không thuộc nhóm miễn học phí. Riêng việc phân loại đối tượng theo khoản 2 Điều 15 '
              'có phù hợp không?',
  'ground_truth_answer': 'Không phù hợp với việc phân loại trong bản văn: khoản 2 Điều 15 liệt kê học sinh, '
                         'sinh viên khuyết tật trong đối tượng miễn học phí. Không thể chỉ viện tự chủ để '
                         'đổi nhóm miễn thành nhóm giảm 50%. Điều 15 này chưa đủ xác định quy trình, số tiền '
                         'cấp bù hoặc phần chênh lệch học phí cụ thể của trường.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 15,
                             'clause': 2,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Trẻ em học mẫu giáo và học sinh, sinh viên khuyết tật.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-15'}],
  'keywords': ['sinh viên khuyết tật nặng',
               'miễn 100% học phí',
               'trường tự chủ tài chính',
               'Điều 15 Nghị định 81/2021',
               'Điều 85 Luật Giáo dục'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art15_part1'],
  'expected_answer_points': ['Sinh viên khuyết tật thuộc nhóm miễn tại khoản 2 Điều 15.',
                             'Tự chủ không phải căn cứ đổi nhóm trong khoản được dẫn.',
                             'Không tự xác định số tiền cấp bù/chênh lệch.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không suy cấp bù/toàn bộ mức học phí trường tự chủ từ Điều 15; chỉ xác '
                                   'định nhóm miễn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_037',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Sơn tự ý nghỉ cả học kỳ, không đăng ký tín chỉ và không xin phép. Nhà trường muốn xem xét xử '
              'lý kỷ luật. Theo Điều 4, Điều 9 và Điều 10 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, phải xem '
              'xét những căn cứ và thủ tục gì trước khi quyết định hình thức?',
  'ground_truth_answer': 'Khoản 1, 2 Điều 4 yêu cầu chấp hành quy chế và học tập/rèn luyện theo kế hoạch. '
                         'Điều 9 yêu cầu xét tính chất, mức độ, hậu quả, nội dung/khung xử lý; không thể chỉ '
                         'từ dữ kiện không đăng ký một kỳ tự động ấn định buộc thôi học. Điều 10 yêu cầu '
                         'kiểm điểm, họp lớp, khoa/đơn vị đề nghị Hội đồng, Hội đồng họp và đề nghị Thủ '
                         'trưởng ra quyết định bằng văn bản. Cần đối chiếu quy chế, khung và chứng cứ cụ thể '
                         'trước khi chọn hình thức.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 4,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Chấp hành chủ trương, đường lối của Đảng, chính sách, pháp '
                                                 'luật của Nhà nước, điều lệ trường đại học và các quy chế, '
                                                 'nội quy của cơ sở giáo dục đại học.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-4'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 4,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Học tập, rèn luyện theo chương trình, kế hoạch giáo dục, '
                                                 'đào tạo của cơ sở giáo dục đại học; chủ động, tích cực tự '
                                                 'học, nghiên cứu, sáng tạo và rèn luyện đạo đức, lối sống.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-4'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Những sinh viên có hành vi vi phạm thì tùy tính chất, '
                                                 'mức độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, '
                                                 'phê bình hoặc phải chịu một trong các hình thức kỷ luật '
                                                 'sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc đơn',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['tự ý bỏ học cả kỳ',
               'không đăng ký tín chỉ',
               'không bảo lưu',
               'buộc thôi học',
               'Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art4',
                         'education_10_2016_tt_bgd_t_annex_10_art9',
                         'education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Nghĩa vụ chấp hành và học theo kế hoạch.',
                             'Xem xét tính chất/mức độ/hậu quả và khung; không tự động buộc thôi học.',
                             'Kiểm điểm, lớp, khoa/đơn vị, Hội đồng, quyết định Thủ trưởng theo Điều 10.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không tự động buộc thôi học do không đăng ký tín chỉ; đối chiếu nghĩa vụ '
                                   'và trình tự có nguồn. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_038',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Thịnh dùng hung khí gây thương tích cho sinh viên khác. Hội đồng đề nghị buộc thôi học. Theo '
              'điểm d khoản 1 Điều 9 và Điều 10 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, cần đối chiếu điều '
              'kiện nào trước khi Thủ trưởng quyết định, thay vì mặc định mọi vụ đánh nhau đều buộc thôi '
              'học?',
  'ground_truth_answer': 'Điểm d khoản 1 Điều 9 nêu trường hợp đang bị đình chỉ mà vẫn tiếp tục vi phạm, '
                         'hoặc vi phạm lần đầu nhưng có tính chất và mức độ đặc biệt nghiêm trọng gây ảnh '
                         'hưởng xấu đến cơ sở và xã hội, hoặc bị xử phạt tù giam. Phải xác định tình tiết, '
                         'mức độ/hậu quả và khung tương ứng, thực hiện trình tự tại Điều 10, Hội đồng kiến '
                         'nghị và Thủ trưởng ra quyết định bằng văn bản. Dữ kiện dùng hung khí cần được đánh '
                         'giá theo các điều kiện này, không đủ tự gán bảng khung 01 năm/buộc thôi học chưa '
                         'có trong corpus.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': 1,
                             'point': 'd',
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Buộc thôi học: áp dụng đối với sinh viên đang trong thời '
                                                 'gian bị đình chỉ học tập mà vẫn tiếp tục vi phạm kỷ luật '
                                                 'hoặc vi phạm lần đầu nhưng có tính chất và mức độ vi phạm '
                                                 'đặc biệt nghiêm trọng, gây ảnh hưởng xấu đến cơ sở giáo '
                                                 'dục đại học và xã hội; vi phạm pháp luật bị xử phạt tù '
                                                 'giam.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc đơn',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['đánh nhau có hung khí',
               'buộc thôi học',
               'vi phạm đặc biệt nghiêm trọng',
               'Điều 6',
               'Điều 9 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art9',
                         'education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Đúng điều kiện tại điểm d khoản 1 Điều 9.',
                             'Đánh giá tình tiết/mức độ/hậu quả và khung.',
                             'Hội đồng kiến nghị, Thủ trưởng ra quyết định theo Điều 10; không gán bảng '
                             'khung chưa thu thập.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'easy',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bỏ khung đánh nhau không có trong corpus; xác định điều kiện đặc biệt '
                                   'nghiêm trọng và quy trình. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_039',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Giảng viên đổi cách tính điểm từ 50% quá trình + 50% thi thành 100% thi khiến sinh viên không '
              'hiểu điểm của mình. Theo khoản 2, 5 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, sinh viên '
              'có những quyền gì về thông tin và kiến nghị trong tình huống này?',
  'ground_truth_answer': 'Khoản 2 Điều 5 cho sinh viên được cung cấp đầy đủ thông tin cá nhân về học tập và '
                         'phổ biến quy chế đào tạo. Khoản 5 cho quyền góp ý/giám sát, kiến nghị trực tiếp '
                         'hoặc qua đại diện hợp pháp, đề đạt và khiếu nại lên Thủ trưởng về quyền lợi chính '
                         'đáng. Sinh viên có thể yêu cầu giải thích căn cứ tính điểm và sử dụng các quyền '
                         'này. Hai khoản không tự xác định quy trình phê duyệt trọng số hay kết quả phúc '
                         'tra.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được tôn trọng và đối xử bình đẳng; được cung cấp đầy đủ '
                                                 'thông tin cá nhân về việc học tập, rèn luyện theo quy định '
                                                 'của cơ sở giáo dục đại học; được phổ biến nội quy, quy chế '
                                                 'về đào tạo, rèn luyện và các chế độ, chính sách của Nhà '
                                                 'nước có liên quan đến sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 5,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Được góp ý kiến, tham gia quản lý và giám sát hoạt động '
                                                 'giáo dục và các điều kiện đảm bảo chất lượng giáo dục; '
                                                 'trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến '
                                                 'nghị các giải pháp góp phần xây dựng và phát triển cơ sở '
                                                 'giáo dục đại học; đề đạt nguyện vọng và khiếu nại lên Thủ '
                                                 'trưởng cơ sở giáo dục đại học giải quyết các vấn đề có '
                                                 'liên quan đến quyền, lợi ích chính đáng của sinh viên.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['tự ý đổi thang điểm',
               'đề cương chi tiết học phần',
               'trọng số điểm thành phần',
               'Điều 10 Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part1',
                         'education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Quyền được thông tin học tập và quy chế.',
                             'Quyền kiến nghị, đề đạt, khiếu nại đúng khoản 5.',
                             'Không kết luận quy trình đổi trọng số từ căn cứ không có.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus không chứng minh quy trình đổi trọng số; chỉ hỏi quyền thông tin '
                                   'và kiến nghị. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_040',
  'domain': 'giao_duc',
  'question_type': 'scenario',
  'question': 'Long đã hoàn thành 140 tín chỉ, GPA 3,2 nhưng trường chưa xác nhận đã đủ điều kiện tốt '
              'nghiệp. Theo khoản 7 Điều 5 Quy chế kèm Thông tư 10/2016/TT-BGDĐT, chỉ từ hai số liệu này có '
              'thể khẳng định Long đương nhiên được cấp bằng không?',
  'ground_truth_answer': 'Không thể khẳng định chỉ từ hai số liệu đó. Khoản 7 Điều 5 ghi quyền được cấp '
                         'bằng, chứng chỉ, bảng điểm và giấy tờ liên quan cho sinh viên đủ điều kiện công '
                         'nhận tốt nghiệp. Khoản này không liệt kê toàn bộ điều kiện tốt nghiệp; 140 tín chỉ '
                         'và GPA 3,2 chưa tự chứng minh mọi điều kiện. Cần đối chiếu chương trình, quy chế '
                         'và xác nhận cụ thể trước khi kết luận.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 5,
                             'clause': 7,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Sinh viên đủ điều kiện công nhận tốt nghiệp được cấp bằng '
                                                 'tốt nghiệp, chứng chỉ, bảng điểm học tập và rèn luyện, các '
                                                 'giấy tờ liên quan và giải quyết các thủ tục hành chính '
                                                 'khác.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5'}],
  'keywords': ['thiếu chứng chỉ quốc phòng',
               'chứng chỉ thể chất',
               'điều kiện tốt nghiệp',
               'Điều 10 Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art5_part2'],
  'expected_answer_points': ['Quyền văn bằng gắn điều kiện công nhận tốt nghiệp.',
                             'Tín chỉ/GPA chưa tự chứng minh mọi điều kiện.',
                             'Không tự thêm danh sách chứng chỉ không được căn cứ này quy định.'],
  'answerable': True,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': None,
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Corpus không có điều kiện tốt nghiệp/giấy chứng chỉ đã nêu; hỏi giới hạn '
                                   'suy luận từ quyền văn bằng. Xem docs/benchmark_150_legal_audit.json.'}},
 {'id': 'GD_041',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Hồ sơ đăng ký dự thi vào lớp 10 trường THPT Chuyên Quốc Học Huế và cách tính điểm ưu tiên thi '
              'chuyên theo quy chế tuyển sinh tỉnh Thừa Thiên Huế quy định như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['lớp 10 chuyên', 'THPT Quốc Học Huế', 'điểm ưu tiên thi chuyên', 'ngoài phạm vi'],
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
 {'id': 'GD_042',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Điều kiện nộp hồ sơ xin học bổng toàn phần Erasmus Mundus của Liên minh Châu Âu dành cho '
              'chương trình thạc sĩ liên kết ngành Khoa học dữ liệu tại Pháp và Đức bao gồm những chứng chỉ '
              'gì?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['học bổng Erasmus Mundus', 'thạc sĩ Châu Âu', 'Pháp và Đức', 'ngoài phạm vi'],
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
 {'id': 'GD_043',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Thủ tục và hồ sơ xin cấp giấy phép thành lập cơ sở giáo dục mầm non độc lập tư thục tại thành '
              'phố Hà Nội được quy định như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['thành lập trường mầm non tư thục', 'giáo dục mầm non', 'Hà Nội', 'ngoài phạm vi'],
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
 {'id': 'GD_044',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Tiêu chuẩn và quy trình xét phong tặng danh hiệu Nhà giáo Nhân dân và Nhà giáo Ưu tú tại Việt '
              'Nam theo bản văn được hỏi được thực hiện theo những tiêu chí thi đua nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['Nhà giáo Nhân dân', 'Nhà giáo Ưu tú', 'thi đua khen thưởng', 'ngoài phạm vi'],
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
 {'id': 'GD_045',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Quy trình xin thị thực (visa) du học sinh Student Route (Tier 4) và yêu cầu chứng minh tài '
              'chính khi nhập học đại học tại Vương quốc Anh (UK) như thế nào?',
  'ground_truth_answer': 'Corpus gồm 15 văn bản được liệt kê trong law_metadata.json không có đủ quy định '
                         'chi tiết để trả lời yêu cầu này. Vì vậy chưa thể đưa ra điều kiện, thủ tục, mức '
                         'tiền hoặc kết luận pháp lý được hỏi từ nguồn hiện có; cần nguồn thuộc phạm vi '
                         'tương ứng trước khi trả lời.',
  'ground_truth_articles': [],
  'keywords': ['visa du học Anh', 'Student Route Tier 4', 'Vương quốc Anh', 'ngoài phạm vi'],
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
 {'id': 'GD_046',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Tôi là sinh viên đại học năm thứ nhất, nếu tôi tự ý nghỉ học liên tiếp 3 tuần thì có bị buộc '
              'thôi học ngay không?',
  'ground_truth_answer': 'Chưa đủ dữ kiện để kết luận buộc thôi học ngay. Điều 9 Quy chế kèm Thông tư '
                         '10/2016/TT-BGDĐT yêu cầu xét tính chất, mức độ, hậu quả và nội dung/khung xử lý; '
                         'Điều 10 quy định trình tự xét kỷ luật. Chỉ biết nghỉ 3 tuần chưa xác định lý do '
                         'nghỉ, quy chế cụ thể, số buổi/học phần, tình trạng kỷ luật và kết quả xử lý. '
                         'Corpus không cung cấp đủ căn cứ chi tiết để quyết định trường hợp của bạn.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Những sinh viên có hành vi vi phạm thì tùy tính chất, '
                                                 'mức độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, '
                                                 'phê bình hoặc phải chịu một trong các hình thức kỷ luật '
                                                 'sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc đơn',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['nghỉ học 3 tuần',
               'buộc thôi học ngay không',
               'thiếu dữ kiện',
               'quy chế nội bộ của trường',
               'Điều 11 Thông tư 08/2021'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art9',
                         'education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Không đủ dữ kiện để kết luận tự động thôi học.',
                             'Cần lý do, quy chế và tình trạng cụ thể.',
                             'Không tự đặt tỷ lệ vắng hoặc bỏ qua trình tự Điều 10.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không bịa tỷ lệ vắng 20–30%; giữ negative thiếu quy chế/dữ kiện. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'GD_047',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Tôi từng bị cảnh cáo nhưng không nhớ ngày ra quyết định và sau đó có vi phạm khác. Hiện tôi '
              'đã được chấm dứt hiệu lực cảnh cáo chưa?',
  'ground_truth_answer': 'Chưa đủ dữ kiện. Khoản 2 Điều 11 Quy chế kèm Thông tư 10/2016/TT-BGDĐT quy định '
                         'cảnh cáo chấm dứt sau 06 tháng nếu không tái phạm hoặc không có vi phạm đến mức '
                         'phải xử lý kỷ luật. Cần ngày quyết định và tính chất, mức độ của vi phạm tiếp '
                         'theo; chỉ biết từng bị cảnh cáo chưa đủ xác định đã chấm dứt hiệu lực.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 11,
                             'clause': 2,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Đối với sinh viên bị kỷ luật cảnh cáo: sau 06 tháng kể từ '
                                                 'ngày có quyết định kỷ luật, nếu sinh viên không tái phạm '
                                                 'hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì '
                                                 'đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật '
                                                 'và được hưởng quyền lợi của sinh viên kể từ ngày quyết '
                                                 'định kỷ luật chấm dứt hiệu lực.',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11'}],
  'keywords': ['cảnh cáo', 'thiếu dữ kiện', '06 tháng'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art11'],
  'expected_answer_points': ['Thiếu ngày quyết định để tính 06 tháng.',
                             'Thiếu thông tin tái phạm/vi phạm đến mức kỷ luật.',
                             'Không kết luận cảnh cáo đã hết hoặc còn chỉ từ dữ kiện hiện có.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Bản corpus có mốc 6,5 thuộc C, nên không dùng nó để tạo negative thiếu '
                                   'mốc; thay bằng thiếu dữ kiện tình trạng kỷ luật. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'GD_048',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Học kỳ này tôi được điểm rèn luyện 75 điểm thì có đủ điều kiện nhận học bổng khuyến khích học '
              'tập không?',
  'ground_truth_answer': 'Chưa đủ căn cứ từ corpus. Khoản 1 Điều 85 Luật Giáo dục 2019 nêu tiêu chí học tập '
                         'và rèn luyện từ khá trở lên, nhưng corpus không có bảng quy đổi điểm rèn luyện nên '
                         'không thể từ 75 suy ra loại nào. Đề bài cũng chưa cho xếp loại học tập. Điều 85 '
                         'không đủ xác minh toàn bộ điều kiện, chỉ tiêu hay quyết định nhận học bổng; cần '
                         'căn cứ quy đổi và quy định chi tiết trước khi kết luận.',
  'ground_truth_articles': [{'law_id': '43/2019/QH14',
                             'article_number': 85,
                             'clause': 1,
                             'point': None,
                             'annex': None,
                             'supporting_quote': 'Nhà nước có chính sách cấp học bổng khuyến khích học tập '
                                                 'cho học sinh đạt kết quả học tập xuất sắc ở trường chuyên, '
                                                 'trường năng khiếu quy định tại Điều 62 của Luật này và '
                                                 'người học có kết quả học tập, rèn luyện từ loại khá trở '
                                                 'lên ở cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học; '
                                                 'cấp học bổng chính sách cho sinh viên hệ cử tuyển, học '
                                                 'sinh trường dự bị đại học, trường phổ thông dân tộc nội '
                                                 'trú, người học trong cơ sở giáo dục nghề nghiệp dành',
                             'record_type': 'article',
                             'source_record_id': 'DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-85'}],
  'keywords': ['rèn luyện 75 điểm',
               'xét học bổng khuyến khích',
               'thiếu dữ kiện',
               'GPA học tập',
               'chỉ tiêu học bổng'],
  'relevant_chunk_ids': ['education_43_2019_qh14_art85'],
  'expected_answer_points': ['Không suy 75 điểm thành xếp loại từ corpus hiện có.',
                             'Thiếu xếp loại học tập và căn cứ chi tiết.',
                             'Điều 85 chỉ là căn cứ tiêu chí chính sách, không xác nhận toàn bộ điều kiện '
                             'học bổng.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không suy 75 điểm thành xếp loại; không tuyên bố thẩm quyền quy đổi khi '
                                   'nguồn không có. Xem docs/benchmark_150_legal_audit.json. Các trích dẫn '
                                   '(nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, không phải kết '
                                   'luận đủ căn cứ về cá nhân.'}},
 {'id': 'GD_049',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Chỉ từ thông tin tôi đang học đại học công lập, có đủ căn cứ xác định tôi thuộc nhóm giảm 50% '
              'học phí tại điểm a khoản 2 Điều 16 bản Nghị định 81/2021/NĐ-CP trong corpus không?',
  'ground_truth_answer': 'Không đủ dữ kiện để xác định bạn có được giảm 50% học phí hay không. Căn cứ khoản '
                         '2 Điều 16 Nghị định 81/2021/NĐ-CP, chính sách giảm 50% học phí chỉ áp dụng cho '
                         "nhóm đối tượng cụ thể: 'Học sinh, sinh viên là con cán bộ, công chức, viên chức, "
                         'công nhân mà cha hoặc mẹ bị tai nạn lao động hoặc mắc bệnh nghề nghiệp được hưởng '
                         "trợ cấp thường xuyên'. Do câu hỏi chưa cung cấp bất kỳ thông tin nào về hoàn cảnh "
                         'gia đình, nghề nghiệp và tình trạng sức khỏe của cha mẹ bạn, nên hệ thống chưa thể '
                         'đưa ra kết luận pháp lý.',
  'ground_truth_articles': [{'law_id': '81/2021/NĐ-CP',
                             'article_number': 16,
                             'clause': 2,
                             'point': 'a',
                             'annex': None,
                             'supporting_quote': 'Trẻ em học mẫu giáo và học sinh, sinh viên là con cán bộ, '
                                                 'công chức, viên chức, công nhân mà cha hoặc mẹ bị tai nạn '
                                                 'lao động hoặc mắc bệnh nghề nghiệp được hưởng trợ cấp '
                                                 'thường xuyên;',
                             'record_type': 'article',
                             'source_record_id': 'DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-16'}],
  'keywords': ['giảm 50% học phí',
               'thiếu dữ kiện',
               'Điều 16 Nghị định 81/2021',
               'con cán bộ bị tai nạn lao động'],
  'relevant_chunk_ids': ['education_81_2021_n_cp_art16'],
  'expected_answer_points': ['Chưa đủ dữ kiện để xác định có được giảm 50% học phí.',
                             'Căn cứ khoản 2 Điều 16 Nghị định 81/2021/NĐ-CP: đối tượng giảm 50% là con cán '
                             'bộ công chức/công nhân bị tai nạn lao động hoặc bệnh nghề nghiệp.',
                             'Cần làm rõ hoàn cảnh gia đình và điều kiện đối tượng cụ thể của người học.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Negative cũng phải khóa phiên bản chính sách, đúng điểm a khoản 2. Xem '
                                   'docs/benchmark_150_legal_audit.json. Các trích dẫn (nếu có) chỉ hỗ trợ '
                                   'giới hạn/các điều kiện cần kiểm tra, không phải kết luận đủ căn cứ về cá '
                                   'nhân.'}},
 {'id': 'GD_050',
  'domain': 'giao_duc',
  'question_type': 'negative',
  'question': 'Theo quy chế đào tạo đại học, sinh viên xếp loại rèn luyện Kém trong một học kỳ thì tự động '
              'bị đuổi học ngay lập tức đúng không?',
  'ground_truth_answer': 'Corpus không đủ căn cứ xác nhận tiền đề tự động đuổi học ngay chỉ vì rèn luyện Kém '
                         'một học kỳ. Điều 9 Quy chế kèm Thông tư 10/2016/TT-BGDĐT quy định các hình thức và '
                         'điều kiện kỷ luật; Điều 10 yêu cầu trình tự xét trước khi Thủ trưởng quyết định. '
                         'Bản Điều 11 Thông tư 08/2021 trong corpus nói về kết quả học tập, không phải bảng '
                         'quy đổi hay xử lý riêng điểm rèn luyện, và bản trích này cần kiểm tra lại với văn '
                         'bản gốc. Cần quy định rèn luyện/đào tạo và tình tiết cụ thể; không khẳng định buộc '
                         'thôi học chỉ có duy nhất nguyên nhân điểm học tập, cũng không nói pháp luật không '
                         'có quy định ngoài corpus.',
  'ground_truth_articles': [{'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 9,
                             'clause': None,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': '1. Những sinh viên có hành vi vi phạm thì tùy tính chất, '
                                                 'mức độ, hậu quả của hành vi vi phạm có thể được nhắc nhở, '
                                                 'phê bình hoặc phải chịu một trong các hình thức kỷ luật '
                                                 'sau:\n'
                                                 'a) Khiển trách: áp dụng đối với sinh viên có hành vi vi '
                                                 'phạm lần đầu nhưng ở mức độ nhẹ;\n'
                                                 'b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách '
                                                 'mà tái phạm hoặc vi phạm ở mức độ nhẹ nhưng hành vi vi '
                                                 'phạm có tính chất thường xuyên hoặc mới vi phạm lần đầu '
                                                 'nhưng mức độ',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9'},
                            {'law_id': '10/2016/TT-BGDĐT',
                             'article_number': 10,
                             'clause': 1,
                             'point': None,
                             'annex': 'QUY CHẾ: Công tác sinh viên đối với chương trình đào tạo đại học hệ '
                                      'chính quy (Ban hành kèm theo Thông tư số 10/2016/TT-BGDĐT ngày 05 '
                                      'tháng 4 năm 2016 của Bộ trưởng Bộ Giáo dục và Đào tạo)',
                             'supporting_quote': 'Thủ tục xét kỷ luật:\n'
                                                 'a) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm '
                                                 'và tự nhận hình thức kỷ luật. Trong trường hợp sinh viên '
                                                 'không chấp hành làm bản tự kiểm điểm thì Hội đồng khen '
                                                 'thưởng và kỷ luật sinh viên vẫn họp để xử lý trên cơ sở '
                                                 'các chứng cứ thu thập được;\n'
                                                 'b) Chủ nhiệm lớp sinh viên chủ trì họp với tập thể lớp '
                                                 'sinh viên, phân tích và đề nghị hình thức kỷ luật gửi khoa '
                                                 'hoặc đơn vị phụ trách công tác sinh viên;\n'
                                                 'c) Khoa hoặc đơn',
                             'record_type': 'article',
                             'source_record_id': 'DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10'}],
  'keywords': ['rèn luyện kém bị đuổi học ngay',
               'tiền đề sai',
               'Điều 11 Thông tư 08/2021',
               'Điều 9 Thông tư 10/2016'],
  'relevant_chunk_ids': ['education_10_2016_tt_bgd_t_annex_10_art9',
                         'education_10_2016_tt_bgd_t_annex_10_art10'],
  'expected_answer_points': ['Không xác nhận tự động đuổi học từ một kỳ rèn luyện Kém.',
                             'Phân biệt kết quả học tập với rèn luyện và kỷ luật.',
                             'Thiếu quy định chi tiết; không phủ định mọi căn cứ buộc thôi học khác.'],
  'answerable': False,
  'evaluation_metadata': {'source_status': 'needs_review',
                          'difficulty': 'medium',
                          'negative_type': 'insufficient_info',
                          'expected_citation_required': True,
                          'notes': 'Snapshot corpus 15 văn bản; không xác nhận pháp luật tại ngày đánh giá. '
                                   'Không nói chỉ có nguyên nhân học tập gây buộc thôi học; negative nhận '
                                   'diện thiếu quy chế rèn luyện. Xem docs/benchmark_150_legal_audit.json. '
                                   'Các trích dẫn (nếu có) chỉ hỗ trợ giới hạn/các điều kiện cần kiểm tra, '
                                   'không phải kết luận đủ căn cứ về cá nhân.'}}]
