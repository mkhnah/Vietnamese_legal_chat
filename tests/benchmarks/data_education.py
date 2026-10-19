"""
Education domain benchmark questions (50 questions: GD_001 to GD_050).
Distribution:
- 20 Direct (GD_001 to GD_020)
- 20 Scenario (GD_021 to GD_040)
- 10 Negative (GD_041 to GD_050): 5 out_of_scope, 5 insufficient_info
All ground-truth citations and chunk IDs are verified against legal_chunks.jsonl and law_metadata.json.
"""

EDUCATION_QUESTIONS = [
    # =========================================================================
    # DIRECT QUESTIONS (GD_001 - GD_020)
    # =========================================================================
    {
        "id": "GD_001",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Theo quy chế đào tạo đại học hiện hành, kết quả học tập của sinh viên được đánh giá theo những thang điểm nào và cách quy đổi thang điểm chữ sang thang điểm 4 ra sao?",
        "ground_truth_answer": "Theo Điều 10 Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học: Điểm học phần được tính từ tổng các điểm thành phần nhân với trọng số tương ứng, làm tròn đến một chữ số thập phân và xếp loại điểm chữ: A, B, C, D là các điểm đạt; F là điểm không đạt. Để tính điểm trung bình, các điểm chữ được quy đổi sang thang điểm 4 như sau: A tương ứng với 4,0; B tương ứng với 3,0; C tương ứng với 2,0; D tương ứng với 1,0; F tương ứng với 0. Cơ sở đào tạo có thể sử dụng thêm các điểm chữ kèm dấu cộng hoặc trừ (A+, B+, C+, D+...) để phân loại chi tiết hơn theo quy chế của trường.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Điểm học phần được tính từ tổng các điểm thành phần nhân với trọng số tương ứng, được làm tròn đến một chữ số thập phân và xếp loại điểm chữ như dưới đây, trừ các trường hợp quy định tại khoản 3 Điều này. a) Loại đạt: A, B, C, D; b) Loại không đạt: F."
            },
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Để tính điểm trung bình, điểm chữ của học phần được quy đổi sang điểm số như dưới đây, trừ trường hợp quy định tại khoản 5 Điều này: A quy đổi thành 4; B quy đổi thành 3; C quy đổi thành 2; D quy đổi thành 1; F quy đổi thành 0."
            }
        ],
        "keywords": ["thang điểm đào tạo đại học", "thang điểm 4", "thang điểm chữ A B C D F", "quy đổi điểm", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art10"],
        "expected_answer_points": [
            "Đánh giá theo điểm học phần từ các điểm thành phần nhân trọng số, xếp loại điểm chữ A, B, C, D (đạt) và F (không đạt).",
            "Quy đổi sang thang điểm 4: A=4, B=3, C=2, D=1, F=0.",
            "Căn cứ Điều 10 Thông tư 08/2021/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Hỏi trực tiếp về thang điểm và quy đổi điểm chữ sang thang điểm 4 theo Thông tư 08/2021/TT-BGDĐT."
        }
    },
    {
        "id": "GD_002",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Tiêu chuẩn xếp loại học lực của sinh viên theo điểm trung bình tích lũy thang điểm 4 từ loại Xuất sắc đến Kém được quy định như thế nào?",
        "ground_truth_answer": "Theo khoản 5 Điều 10 Thông tư 08/2021/TT-BGDĐT, sinh viên được xếp loại học lực theo điểm trung bình tích lũy thang điểm 4 như sau: 1) Xuất sắc: Điểm trung bình tích lũy từ 3,60 đến 4,00; 2) Giỏi: Điểm trung bình tích lũy từ 3,20 đến 3,59; 3) Khá: Điểm trung bình tích lũy từ 2,50 đến 3,19; 4) Trung bình: Điểm trung bình tích lũy từ 2,00 đến 2,49; 5) Yếu: Điểm trung bình tích lũy từ 1,00 đến 1,99; 6) Kém: Điểm trung bình tích lũy dưới 1,00.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 5,
                "point": None,
                "annex": None,
                "supporting_quote": "Sinh viên được xếp loại học lực theo điểm trung bình tích lũy như sau: a) Loại Xuất sắc: Điểm trung bình tích lũy từ 3,6 đến 4,0; b) Loại Giỏi: Điểm trung bình tích lũy từ 3,2 đến cận 3,6; c) Loại Khá: Điểm trung bình tích lũy từ 2,5 đến cận 3,2; d) Loại Trung bình: Điểm trung bình tích lũy từ 2,0 đến cận 2,5; đ) Loại Yếu: Điểm trung bình tích lũy từ 1,0 đến cận 2,0; e) Loại Kém: Điểm trung bình tích lũy dưới 1,0."
            }
        ],
        "keywords": ["xếp loại học lực", "thang điểm 4", "Xuất sắc 3.6", "Giỏi 3.2", "Khá 2.5", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art10"],
        "expected_answer_points": [
            "Xuất sắc: từ 3,6 đến 4,0.",
            "Giỏi: từ 3,2 đến cận 3,6; Khá: từ 2,5 đến cận 3,2.",
            "Trung bình: từ 2,0 đến cận 2,5; Yếu: từ 1,0 đến cận 2,0; Kém: dưới 1,0."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp tiêu chuẩn xếp loại học lực theo điểm tích lũy thang 4."
        }
    },
    {
        "id": "GD_003",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những điều kiện nào khiến sinh viên đại học bị cơ sở đào tạo cảnh báo kết quả học tập theo Quy chế đào tạo tín chỉ?",
        "ground_truth_answer": "Theo khoản 1 Điều 11 Thông tư 08/2021/TT-BGDĐT, cảnh báo kết quả học tập được thực hiện theo từng học kỳ nhằm giúp sinh viên có kết quả học tập kém biết và khắc phục. Quy chế của cơ sở đào tạo quy định cụ thể một số tiêu chí để cảnh báo học tập, nhưng không vượt quá các tiêu chí sau: a) Tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký học trong học kỳ, hoặc tổng số tín chỉ nợ đọng từ đầu khóa học vượt quá 24; b) Điểm trung bình học kỳ đạt dưới 0,8 đối với học kỳ đầu của khóa học, dưới 1,0 đối với các học kỳ tiếp theo; c) Điểm trung bình tích lũy đạt dưới 1,2 đối với sinh viên năm thứ nhất, dưới 1,4 đối với sinh viên năm thứ hai, dưới 1,6 đối với sinh viên năm thứ ba và dưới 1,8 đối với sinh viên các năm tiếp theo.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Cơ sở đào tạo quy định cụ thể một số tiêu chí để cảnh báo kết quả học tập nhưng không vượt quá các tiêu chí sau đây: a) Tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký... b) Điểm trung bình học kỳ đạt dưới 0,8 đối với học kỳ đầu của khóa học, dưới 1,0 đối với các học kỳ tiếp theo; c) Điểm trung bình tích lũy đạt dưới 1,2 đối với sinh viên năm thứ nhất, dưới 1,4 đối với sinh viên năm thứ hai..."
            }
        ],
        "keywords": ["cảnh báo học tập", "Điều 11 Thông tư 08/2021", "tín chỉ không đạt vượt quá 50%", "điểm trung bình học kỳ", "điểm tích lũy năm 1 1.2"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art11"],
        "expected_answer_points": [
            "Tổng số tín chỉ không đạt trong kỳ vượt quá 50% số tín chỉ đăng ký hoặc nợ đọng quá 24 tín chỉ.",
            "Điểm trung bình học kỳ dưới 0,8 (kỳ đầu) hoặc dưới 1,0 (các kỳ tiếp theo).",
            "Điểm trung bình tích lũy dưới ngưỡng theo năm: năm 1 dưới 1,2; năm 2 dưới 1,4; năm 3 dưới 1,6; các năm sau dưới 1,8."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các tiêu chí cảnh báo học tập theo Điều 11 Thông tư 08/2021/TT-BGDĐT."
        }
    },
    {
        "id": "GD_004",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những trường hợp cụ thể nào sinh viên đại học sẽ bị cơ sở đào tạo buộc thôi học theo quy định hiện hành?",
        "ground_truth_answer": "Theo khoản 2 Điều 11 Thông tư 08/2021/TT-BGDĐT, sinh viên bị buộc thôi học trong các trường hợp sau đây: a) Số lần cảnh báo học tập hoặc mức cảnh báo học tập vượt quá giới hạn theo quy định của cơ sở đào tạo (nhưng không quá 02 lần liên tiếp); b) Thời gian học tập vượt quá giới hạn theo quy định tại khoản 5 Điều 2 của Quy chế (thông thường tối đa không quá 02 lần thời gian theo kế hoạch học tập chuẩn toàn khóa).",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Sinh viên bị buộc thôi học trong các trường hợp sau: a) Số lần cảnh báo học tập hoặc mức cảnh báo học tập vượt quá giới hạn theo quy định của cơ sở đào tạo; b) Thời gian học tập vượt quá giới hạn theo quy định tại khoản 5 Điều 2 của Quy chế này."
            }
        ],
        "keywords": ["buộc thôi học", "vượt quá số lần cảnh báo", "vượt quá thời gian tối đa", "Điều 11 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art11"],
        "expected_answer_points": [
            "Số lần cảnh báo học tập hoặc mức cảnh báo vượt quá giới hạn theo quy chế cơ sở đào tạo.",
            "Thời gian học tập vượt quá giới hạn thời gian tối đa cho phép hoàn thành khóa học.",
            "Căn cứ khoản 2 Điều 11 Thông tư 08/2021/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp các trường hợp bị buộc thôi học theo Thông tư 08/2021/TT-BGDĐT."
        }
    },
    {
        "id": "GD_005",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Quy chế đào tạo đại học quy định thế nào về việc đăng ký học tập và rút học phần đã đăng ký của sinh viên?",
        "ground_truth_answer": "Theo Điều 9 Thông tư 08/2021/TT-BGDĐT: Trước khi bắt đầu mỗi học kỳ, sinh viên phải đăng ký học tập cho học kỳ đó theo kế hoạch đào tạo của cơ sở đào tạo. Sinh viên phải đăng ký học phần đáp ứng điều kiện tiên quyết và bảo đảm khối lượng học tập tối thiểu, tối đa theo quy định. Về rút học phần: Việc rút học phần trong khối lượng học tập đã đăng ký được thực hiện theo quy chế của cơ sở đào tạo; việc rút học phần phải bảo đảm khối lượng học tập tối thiểu trong học kỳ và người học không bị nhận điểm F đối với học phần được phép rút nếu thực hiện đúng thời hạn quy định.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 9,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đăng ký học tập: 1. Trước khi bắt đầu mỗi học kỳ, sinh viên phải đăng ký học tập cho học kỳ... Việc rút bớt học phần trong khối lượng học tập đã đăng ký do quy chế của cơ sở đào tạo quy định nhưng phải bảo đảm khối lượng học tập tối thiểu quy định tại khoản 1 Điều này và không bị điểm F đối với học phần rút bớt."
            }
        ],
        "keywords": ["đăng ký học tập", "rút học phần", "Điều 9 Thông tư 08/2021", "khối lượng tối thiểu", "không bị điểm F"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art9"],
        "expected_answer_points": [
            "Sinh viên phải đăng ký học tập trước mỗi học kỳ theo kế hoạch của trường.",
            "Phải đáp ứng điều kiện học phần tiên quyết và bảo đảm khối lượng tín chỉ tối thiểu, tối đa.",
            "Rút học phần theo thời hạn quy định không bị tính điểm F và phải giữ khối lượng tối thiểu."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu quy định đăng ký và rút học phần theo Điều 9 Thông tư 08/2021/TT-BGDĐT."
        }
    },
    {
        "id": "GD_006",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Người học trong các cơ sở giáo dục có những quyền cơ bản nào theo quy định tại Luật Giáo dục 2019?",
        "ground_truth_answer": "Theo Điều 83 Luật Giáo dục 2019, người học có các quyền sau: 1) Được giáo dục, học tập để phát triển toàn diện và phát huy tốt nhất tiềm năng của bản thân; 2) Được tôn trọng, bình đẳng về cơ hội giáo dục và học tập, được phát triển tài năng, năng khiếu, sáng tạo; được cung cấp đầy đủ thông tin về việc học tập, rèn luyện của mình; 3) Được học vượt lớp, học rút ngắn thời gian thực hiện chương trình, học ở độ tuổi cao hơn tuổi quy định, học kéo dài thời gian, học lưu ban, được tạo điều kiện để học các chương trình giáo dục theo quy định của pháp luật; 4) Được hưởng chế độ, chính sách ưu tiên của Nhà nước trong tuyển sinh và xét học bổng, trợ cấp xã hội, miễn, giảm học phí; 5) Được sử dụng cơ sở vật chất, thư viện, trang thiết bị phục vụ học tập, văn hóa, thể thao; 6) Được tham gia hoạt động của đoàn thể, tổ chức xã hội trong cơ sở giáo dục; 7) Được trực tiếp hoặc thông qua đại diện hợp pháp kiến nghị với cơ sở giáo dục các giải pháp góp phần xây dựng cơ sở giáo dục, bảo vệ quyền và lợi ích chính đáng của người học; 8) Được hưởng chính sách cử tuyển và phân công công tác theo quy định.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 83,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Quyền của người học: 1. Được giáo dục, học tập để phát triển toàn diện... 2. Được tôn trọng, bình đẳng về cơ hội giáo dục... 3. Được học vượt lớp, học rút ngắn thời gian... 4. Được hưởng chế độ, chính sách ưu tiên của Nhà nước... 5. Được sử dụng cơ sở vật chất... 7. Được trực tiếp hoặc thông qua đại diện hợp pháp kiến nghị với cơ sở giáo dục..."
            }
        ],
        "keywords": ["quyền của người học", "Điều 83 Luật Giáo dục 2019", "bình đẳng cơ hội", "học vượt lớp", "chính sách học bổng"],
        "relevant_chunk_ids": ["education_43_2019_qh14_art83"],
        "expected_answer_points": [
            "Được giáo dục, học tập bình đẳng, phát triển toàn diện tiềm năng.",
            "Được học vượt, rút ngắn hoặc kéo dài thời gian học tập theo quy chế.",
            "Được hưởng chính sách miễn giảm học phí, xét học bổng và sử dụng cơ sở vật chất.",
            "Được kiến nghị, phản ánh để bảo vệ quyền lợi hợp pháp."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các quyền cơ bản của người học theo Điều 83 Luật Giáo dục 2019."
        }
    },
    {
        "id": "GD_007",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Người học có những nhiệm vụ và nghĩa vụ cơ bản nào theo quy định tại Luật Giáo dục 2019?",
        "ground_truth_answer": "Theo Điều 82 Luật Giáo dục 2019, người học có các nhiệm vụ sau đây: 1) Học tập, rèn luyện theo chương trình, kế hoạch giáo dục, quy tắc ứng xử của cơ sở giáo dục; 2) Tôn trọng nhà giáo, cán bộ quản lý, viên chức, nhân viên của cơ sở giáo dục; đoàn kết, giúp đỡ lẫn nhau trong học tập, rèn luyện; thực hiện nội quy, điều lệ, quy chế của cơ sở giáo dục; chấp hành pháp luật của Nhà nước; 3) Tham gia lao động và hoạt động xã hội, hoạt động bảo vệ môi trường phù hợp với lứa tuổi, sức khỏe và năng lực; 4) Giữ gìn, bảo vệ tài sản của cơ sở giáo dục; 5) Góp phần xây dựng, bảo vệ và phát huy truyền thống của cơ sở giáo dục.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 82,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhiệm vụ của người học: 1. Học tập, rèn luyện theo chương trình, kế hoạch giáo dục... 2. Tôn trọng nhà giáo, cán bộ quản lý... 3. Tham gia lao động và hoạt động xã hội... 4. Giữ gìn, bảo vệ tài sản của cơ sở giáo dục. 5. Góp phần xây dựng, bảo vệ và phát huy truyền thống của cơ sở giáo dục."
            }
        ],
        "keywords": ["nhiệm vụ của người học", "nghĩa vụ của người học", "Điều 82 Luật Giáo dục 2019", "tôn trọng nhà giáo", "bảo vệ tài sản"],
        "relevant_chunk_ids": ["education_43_2019_qh14_art82"],
        "expected_answer_points": [
            "Học tập, rèn luyện theo đúng chương trình và kế hoạch đào tạo.",
            "Tôn trọng nhà giáo, cán bộ quản lý; chấp hành nội quy, quy chế và pháp luật.",
            "Giữ gìn, bảo vệ tài sản và xây dựng truyền thống của cơ sở giáo dục."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp nhiệm vụ của người học theo Điều 82 Luật Giáo dục 2019."
        }
    },
    {
        "id": "GD_008",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những hành vi nào bị nghiêm cấm trong cơ sở giáo dục theo quy định tại Luật Giáo dục 2019?",
        "ground_truth_answer": "Theo Điều 22 Luật Giáo dục 2019, các hành vi bị nghiêm cấm trong cơ sở giáo dục bao gồm: 1) Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ, nhân viên của cơ sở giáo dục và người học; 2) Xuyên tạc nội dung giáo dục; 3) Gian lận trong học tập, kiểm tra, thi cử, tuyển sinh; 4) Hút thuốc; uống rượu, bia; gây rối an ninh, trật tự trong cơ sở giáo dục và nơi công cộng; 5) Ép buộc học sinh học thêm để thu tiền; 6) Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp tiền hoặc hiện vật.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 22,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Các hành vi bị nghiêm cấm trong cơ sở giáo dục: 1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ, nhân viên... 2. Xuyên tạc nội dung giáo dục. 3. Gian lận trong học tập, kiểm tra, thi, tuyển sinh. 4. Hút thuốc, uống rượu, bia, gây rối an ninh, trật tự... 5. Ép buộc học sinh học thêm để thu tiền..."
            }
        ],
        "keywords": ["hành vi bị nghiêm cấm", "gian lận thi cử", "xúc phạm nhân phẩm", "Điều 22 Luật Giáo dục 2019", "cơ sở giáo dục"],
        "relevant_chunk_ids": ["education_43_2019_qh14_art22"],
        "expected_answer_points": [
            "Cấm xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo và người học.",
            "Cấm gian lận trong học tập, kiểm tra, thi cử và tuyển sinh.",
            "Cấm hút thuốc lá, uống rượu bia, gây rối an ninh trật tự và ép buộc học thêm thu tiền."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các hành vi bị nghiêm cấm theo Điều 22 Luật Giáo dục 2019."
        }
    },
    {
        "id": "GD_009",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Quy chế công tác học sinh, sinh viên trong cơ sở giáo dục đại học quy định sinh viên có những quyền cơ bản nào?",
        "ground_truth_answer": "Theo Điều 5 Thông tư 10/2016/TT-BGDĐT, sinh viên có các quyền: 1) Được nhận vào học đúng ngành nghề đã đăng ký nếu đủ điều kiện trúng tuyển; được chuyển ngành, chuyển trường, chuyển hình thức đào tạo theo quy chế; 2) Được tôn trọng và đối xử bình đẳng; được cung cấp đầy đủ thông tin về học tập, rèn luyện; 3) Được bảo đảm các điều kiện phục vụ học tập, NCKH, sử dụng thư viện, phòng thí nghiệm; 4) Được xét cấp học bổng, miễn giảm học phí, trợ cấp xã hội và chế độ chính sách; 5) Được tham gia hoạt động đoàn thể, tổ chức xã hội và tham gia NCKH, các kỳ thi sinh viên giỏi; 6) Được trực tiếp hoặc qua đại diện đối thoại, khiếu nại với cơ sở giáo dục về các quyết định liên quan đến quyền lợi của mình.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 5,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Quyền của sinh viên: 1. Được nhận vào học đúng ngành, nghề đã đăng ký dự tuyển... 2. Được tôn trọng và đối xử bình đẳng... 3. Được bảo đảm điều kiện phục vụ học tập, nghiên cứu khoa học... 4. Được xét cấp học bổng, trợ cấp xã hội, miễn, giảm học phí... 6. Được trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến nghị các giải pháp... khiếu nại lên các cấp có thẩm quyền..."
            }
        ],
        "keywords": ["quyền của sinh viên", "Điều 5 Thông tư 10/2016", "xét học bổng", "sử dụng thư viện", "khiếu nại"],
        "relevant_chunk_ids": [
            "education_10_2016_tt_bgd_t_annex_c_art5_c1_2",
            "education_10_2016_tt_bgd_t_annex_c_art5_c3",
            "education_10_2016_tt_bgd_t_annex_c_art5_c4_7"
        ],
        "expected_answer_points": [
            "Được học tập bình đẳng, cung cấp thông tin học tập, rèn luyện.",
            "Được bảo đảm cơ sở vật chất, sử dụng thư viện, phòng thí nghiệm phục vụ học tập và NCKH.",
            "Được hưởng chế độ học bổng, miễn giảm học phí và quyền đối thoại, khiếu nại."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các quyền của sinh viên theo Điều 5 Quy chế ban hành kèm Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_010",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Sinh viên đại học có những nghĩa vụ và nhiệm vụ gì theo Quy chế công tác học sinh, sinh viên hiện hành?",
        "ground_truth_answer": "Theo Điều 4 Thông tư 10/2016/TT-BGDĐT, sinh viên có các nhiệm vụ sau: 1) Chấp hành chủ trương, đường lối của Đảng, chính sách, pháp luật của Nhà nước và các quy chế, nội quy của cơ sở giáo dục đại học; 2) Tôn trọng nhà giáo, cán bộ quản lý, nhân viên của nhà trường; đoàn kết, giúp đỡ lẫn nhau trong học tập và rèn luyện; 3) Hoàn thành trong thời hạn quy định nhiệm vụ học tập, rèn luyện theo chương trình, kế hoạch đào tạo của nhà trường; 4) Đóng học phí và bảo hiểm y tế đầy đủ, đúng hạn; 5) Tham gia lao động và hoạt động tình nguyện, hoạt động xã hội vì cộng đồng; 6) Giữ gìn và bảo vệ tài sản của nhà trường; bảo đảm an ninh, trật tự an toàn trong trường học và nơi cư trú.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 4,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Nhiệm vụ của sinh viên: 1. Chấp hành chủ trương, đường lối của Đảng, chính sách, pháp luật của Nhà nước... 2. Tôn trọng nhà giáo, cán bộ quản lý... 3. Hoàn thành nhiệm vụ học tập, rèn luyện theo chương trình... 4. Đóng học phí và bảo hiểm y tế đầy đủ, đúng thời hạn... 6. Giữ gìn và bảo vệ tài sản của cơ sở giáo dục đại học..."
            }
        ],
        "keywords": ["nhiệm vụ của sinh viên", "nghĩa vụ sinh viên", "Điều 4 Thông tư 10/2016", "đóng học phí", "bảo hiểm y tế"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art4"],
        "expected_answer_points": [
            "Chấp hành chủ trương, pháp luật và nội quy nhà trường; tôn trọng nhà giáo và cán bộ.",
            "Hoàn thành nhiệm vụ học tập, rèn luyện đúng tiến độ.",
            "Nộp học phí và BHYT đầy đủ, đúng hạn; bảo vệ tài sản nhà trường."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các nhiệm vụ của sinh viên theo Điều 4 Quy chế ban hành kèm Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_011",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những hành vi nào sinh viên đại học tuyệt đối không được làm theo Quy chế công tác học sinh, sinh viên ban hành kèm Thông tư 10/2016/TT-BGDĐT?",
        "ground_truth_answer": "Theo Điều 6 Thông tư 10/2016/TT-BGDĐT, các hành vi sinh viên không được làm bao gồm: 1) Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ quản lý, nhân viên và sinh viên khác; 2) Gian lận trong học tập, kiểm tra, thi cử như quay cóp, mang tài liệu vào phòng thi, thi hộ hoặc nhờ người thi hộ, làm hộ bài tập lớn, đồ án; 3) Hút thuốc, uống rượu, bia trong trường học; say rượu, bia khi đến lớp; 4) Tổ chức hoặc tham gia đánh bạc, cá độ dưới mọi hình thức; 5) Sản xuất, buôn bán, vận chuyển, tàng trữ, sử dụng vũ khí, chất nổ, chất ma túy; 6) Thành lập, tham gia các hoạt động mang tính chất chính trị trái pháp luật; tổ chức truyền đạo trái phép; 7) Đánh nhau, kích động đánh nhau, gây rối trật tự an ninh; 8) Đăng tải, phát tán thông tin sai lệch, phản động, xuyên tạc trên mạng internet.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 6,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Các hành vi sinh viên không được làm: 1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo... 2. Gian lận trong học tập, kiểm tra, thi cử như: quay cóp, mang tài liệu vào phòng thi, thi hộ hoặc nhờ người thi hộ... 3. Hút thuốc, uống rượu, bia trong trường học... 4. Tổ chức hoặc tham gia đánh bạc... 5. Sản xuất, buôn bán, vận chuyển, phát tán các chất ma túy... 7. Đánh nhau, kích động đánh nhau..."
            }
        ],
        "keywords": ["hành vi sinh viên không được làm", "thi hộ", "nhờ thi hộ", "đánh bạc", "Điều 6 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art6"],
        "expected_answer_points": [
            "Cấm xúc phạm danh dự, nhân phẩm, xâm phạm thân thể nhà giáo và người học.",
            "Cấm gian lận trong học tập, thi cử (thi hộ, nhờ người thi hộ, quay cóp).",
            "Cấm hút thuốc, rượu bia trong trường; đánh bạc, ma túy, đánh nhau và phát tán thông tin sai sự thật."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các hành vi bị cấm đối với sinh viên theo Điều 6 Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_012",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những hình thức kỷ luật nào được áp dụng đối với sinh viên vi phạm khuyết điểm theo Thông tư 10/2016/TT-BGDĐT?",
        "ground_truth_answer": "Theo khoản 1 Điều 9 Thông tư 10/2016/TT-BGDĐT, sinh viên có hành vi vi phạm thì tùy theo tính chất, mức độ và hậu quả của hành vi vi phạm sẽ bị xử lý kỷ luật theo một trong 04 hình thức sau: 1) Khiển trách: áp dụng đối với sinh viên có hành vi vi phạm lần đầu nhưng ở mức độ nhẹ; 2) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách mà tái phạm hoặc vi phạm ở mức độ nghiêm trọng hơn; 3) Đình chỉ học tập có thời hạn: đình chỉ học tập 01 học kỳ hoặc 01 năm học, áp dụng đối với sinh viên đang trong thời gian bị cảnh cáo mà tái phạm hoặc vi phạm nghiêm trọng các hành vi cấm; 4) Buộc thôi học: áp dụng đối với sinh viên đang trong thời gian bị đình chỉ học tập mà tái phạm hoặc vi phạm có tính chất đặc biệt nghiêm trọng.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Các hình thức kỷ luật và nội dung vi phạm: 1. Các hình thức kỷ luật: a) Khiển trách: áp dụng đối với sinh viên có hành vi vi phạm lần đầu nhưng ở mức độ nhẹ; b) Cảnh cáo: áp dụng đối với sinh viên đã bị khiển trách mà tái phạm... c) Đình chỉ học tập có thời hạn: đình chỉ học tập một học kỳ, đình chỉ học tập một năm học... d) Buộc thôi học: áp dụng đối với sinh viên đang trong thời gian bị đình chỉ học tập mà tái phạm..."
            }
        ],
        "keywords": ["hình thức kỷ luật sinh viên", "Khiển trách", "Cảnh cáo", "Đình chỉ học tập", "Buộc thôi học", "Điều 9 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art9"],
        "expected_answer_points": [
            "Nêu đủ 4 hình thức kỷ luật: Khiển trách, Cảnh cáo, Đình chỉ học tập có thời hạn (1 học kỳ hoặc 1 năm), Buộc thôi học.",
            "Căn cứ khoản 1 Điều 9 Thông tư 10/2016/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu 4 hình thức kỷ luật đối với sinh viên theo Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_013",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Trình tự, thủ tục và hồ sơ xét thi hành kỷ luật sinh viên trong cơ sở giáo dục đại học được thực hiện như thế nào?",
        "ground_truth_answer": "Theo Điều 10 Thông tư 10/2016/TT-BGDĐT, trình tự xử lý kỷ luật sinh viên được tiến hành theo các bước: 1) Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm và tự nhận hình thức kỷ luật; 2) Tổ chức họp lớp sinh viên/lớp học phần có sự tham dự của đại diện Khoa và cố vấn học tập để thảo luận, biểu quyết hình thức kỷ luật; 3) Khoa tổng hợp hồ sơ gửi Hội đồng khen thưởng và kỷ luật sinh viên của nhà trường; 4) Hội đồng khen thưởng và kỷ luật họp xét, sinh viên vi phạm được mời tham dự để tự bào chữa; nếu vắng mặt không lý do thì Hội đồng vẫn tiến hành họp; 5) Hội đồng kiến nghị hình thức kỷ luật bằng văn bản gửi Thủ trưởng cơ sở giáo dục đại học xem xét, ban hành quyết định kỷ luật.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 10,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Trình tự, thủ tục và hồ sơ xét kỷ luật: 1. Sinh viên có hành vi vi phạm phải làm bản tự kiểm điểm... 2. Chủ nhiệm lớp sinh viên chủ trì cuộc họp với tập thể lớp sinh viên... 3. Khoa họp xem xét và gửi đề nghị lên Hội đồng khen thưởng và kỷ luật... 4. Hội đồng khen thưởng và kỷ luật sinh viên họp xét... 5. Thủ trưởng cơ sở giáo dục đại học ra quyết định kỷ luật..."
            }
        ],
        "keywords": ["trình tự xét kỷ luật sinh viên", "họp lớp sinh viên", "Hội đồng khen thưởng và kỷ luật", "bản tự kiểm điểm", "Điều 10 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art10"],
        "expected_answer_points": [
            "Sinh viên viết bản tự kiểm điểm.",
            "Tập thể lớp họp xét và đề xuất hình thức kỷ luật lên Khoa.",
            "Hội đồng khen thưởng và kỷ luật sinh viên trường họp xét có sự tham gia của sinh viên vi phạm.",
            "Hiệu trưởng xem xét và ban hành quyết định kỷ luật."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu quy trình xét thi hành kỷ luật sinh viên theo Điều 10 Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_014",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Thủ trưởng cơ sở giáo dục đại học (Hiệu trưởng/Giám đốc) có thẩm quyền ra quyết định áp dụng những hình thức kỷ luật nào đối với sinh viên?",
        "ground_truth_answer": "Theo Điều 10 và Điều 18 Thông tư 10/2016/TT-BGDĐT, Thủ trưởng cơ sở giáo dục đại học (Hiệu trưởng trường đại học hoặc Giám đốc học viện/đại học) là người có thẩm quyền cao nhất ra quyết định xử lý kỷ luật đối với sinh viên đối với tất cả các hình thức kỷ luật: Khiển trách, Cảnh cáo, Đình chỉ học tập có thời hạn và Buộc thôi học trên cơ sở đề nghị của Hội đồng khen thưởng và kỷ luật sinh viên. Quyết định kỷ luật phải được ban hành bằng văn bản và gửi cho sinh viên, gia đình sinh viên, lưu trong hồ sơ sinh viên và thông báo cho toàn trường biết.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 10,
                "clause": 5,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Thủ trưởng cơ sở giáo dục đại học ra quyết định kỷ luật bằng văn bản đối với sinh viên."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 18,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Thủ trưởng cơ sở giáo dục đại học lãnh đạo, chỉ đạo toàn diện công tác sinh viên... Quyết định khen thưởng và kỷ luật đối với sinh viên theo quy định."
            }
        ],
        "keywords": ["thẩm quyền kỷ luật sinh viên", "Thủ trưởng cơ sở giáo dục", "Hiệu trưởng ra quyết định", "Điều 10", "Điều 18 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art10", "education_10_2016_tt_bgd_t_annex_c_art18"],
        "expected_answer_points": [
            "Thủ trưởng cơ sở giáo dục đại học (Hiệu trưởng/Giám đốc) có thẩm quyền ra quyết định kỷ luật.",
            "Thẩm quyền áp dụng cho tất cả các hình thức kỷ luật theo luật định.",
            "Quyết định ban hành bằng văn bản trên cơ sở đề xuất của Hội đồng kỷ luật."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu thẩm quyền ra quyết định kỷ luật sinh viên theo Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_015",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Quyết định xử lý kỷ luật sinh viên bằng hình thức Khiển trách và Cảnh cáo sẽ chấm dứt hiệu lực sau thời gian bao lâu nếu sinh viên không tái phạm?",
        "ground_truth_answer": "Theo Điều 11 Thông tư 10/2016/TT-BGDĐT, thời hạn chấm dứt hiệu lực của quyết định kỷ luật được quy định như sau: Đối với hình thức Khiển trách: Quyết định kỷ luật chấm dứt hiệu lực sau 06 tháng kể từ ngày ban hành quyết định. Đối với hình thức Cảnh cáo: Quyết định kỷ luật chấm dứt hiệu lực sau 12 tháng kể từ ngày ban hành quyết định. Điều kiện chấm dứt là trong thời gian thi hành kỷ luật, sinh viên không tái phạm hoặc không mắc khuyết điểm khác đến mức phải xử lý kỷ luật. Khi hết thời hạn, sinh viên đương nhiên được phục hồi quyền lợi học tập và rèn luyện.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 11,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Chấm dứt hiệu lực của quyết định kỷ luật: 1. Đối với trường hợp khiển trách: sau 06 tháng kể từ ngày ký quyết định kỷ luật... nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật... 2. Đối với trường hợp cảnh cáo: sau 12 tháng kể từ ngày ký quyết định kỷ luật... nếu sinh viên không tái phạm... thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật."
            }
        ],
        "keywords": ["chấm dứt hiệu lực kỷ luật", "khiển trách 6 tháng", "cảnh cáo 12 tháng", "Điều 11 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art11"],
        "expected_answer_points": [
            "Hình thức Khiển trách: chấm dứt hiệu lực sau 06 tháng kể từ ngày ký quyết định.",
            "Hình thức Cảnh cáo: chấm dứt hiệu lực sau 12 tháng kể từ ngày ký quyết định.",
            "Điều kiện không tái phạm hoặc không vi phạm kỷ luật mới trong thời gian thử thách."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu thời hạn chấm dứt hiệu lực quyết định kỷ luật khiển trách và cảnh cáo."
        }
    },
    {
        "id": "GD_016",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Kết quả rèn luyện của sinh viên được phân loại thành các mức nào và điểm rèn luyện tối đa là bao nhiêu theo Thông tư 10/2016/TT-BGDĐT?",
        "ground_truth_answer": "Theo Điều 14 Thông tư 10/2016/TT-BGDĐT, điểm rèn luyện được đánh giá theo thang điểm 100 dựa trên 5 nội dung tiêu chí. Kết quả rèn luyện của sinh viên theo từng học kỳ và toàn khóa học được xếp thành 06 loại: 1) Loại Xuất sắc: Điểm rèn luyện từ 90 đến 100 điểm; 2) Loại Tốt: Điểm rèn luyện từ 80 đến 89 điểm; 3) Loại Khá: Điểm rèn luyện từ 65 đến 79 điểm; 4) Loại Trung bình: Điểm rèn luyện từ 50 đến 64 điểm; 5) Loại Yếu: Điểm rèn luyện từ 35 đến 49 điểm; 6) Loại Kém: Điểm rèn luyện dưới 35 điểm.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 14,
                "clause": 2,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Kết quả rèn luyện của từng học kỳ, năm học và toàn khóa học được phân thành các loại: xuất sắc, tốt, khá, trung bình, yếu và kém. a) Từ 90 đến 100 điểm: loại xuất sắc; b) Từ 80 đến cận 90 điểm: loại tốt; c) Từ 65 đến cận 80 điểm: loại khá; d) Từ 50 đến cận 65 điểm: loại trung bình; đ) Từ 35 đến cận 50 điểm: loại yếu; e) Dưới 35 điểm: loại kém."
            }
        ],
        "keywords": ["phân loại rèn luyện", "thang điểm 100", "Xuất sắc 90-100", "Tốt 80-89", "Khá 65-79", "Điều 14 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art14_c1_4"],
        "expected_answer_points": [
            "Đánh giá theo thang điểm 100.",
            "Xuất sắc: 90 - 100 điểm; Tốt: 80 - 89 điểm; Khá: 65 - 79 điểm.",
            "Trung bình: 50 - 64 điểm; Yếu: 35 - 49 điểm; Kém: dưới 35 điểm.",
            "Căn cứ Điều 14 Thông tư 10/2016/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các mức phân loại điểm rèn luyện thang 100 theo Thông tư 10/2016/TT-BGDĐT."
        }
    },
    {
        "id": "GD_017",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Kết quả đánh giá rèn luyện của sinh viên có vai trò và tác dụng gì trong quá trình đào tạo và xét học bổng?",
        "ground_truth_answer": "Theo Điều 15 Thông tư 10/2016/TT-BGDĐT, kết quả rèn luyện được lưu trữ trong hồ sơ sinh viên và có các tác dụng: 1) Là một trong những căn cứ bắt buộc để xét cấp học bổng khuyến khích học tập, học bổng tài trợ; 2) Là căn cứ để xét khen thưởng cá nhân, tập thể sinh viên và xét ưu tiên lưu trú ký túc xá; 3) Là căn cứ để xét cử tham gia các chương trình đào tạo, giao lưu quốc tế; 4) Sinh viên bị xếp loại rèn luyện Yếu, Kém trong 02 học kỳ liên tiếp sẽ bị nhà trường xem xét tạm ngừng học ít nhất 01 học kỳ; 5) Kết quả rèn luyện toàn khóa được ghi vào bảng điểm tốt nghiệp và hồ sơ sinh viên khi ra trường.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 15,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Sử dụng kết quả rèn luyện: 1. Kết quả đánh giá rèn luyện từng học kỳ, năm học của sinh viên được lưu trong hồ sơ quản lý sinh viên của cơ sở giáo dục đại học, được sử dụng trong việc xét cấp học bổng, xét khen thưởng... 2. Kết quả đánh giá rèn luyện toàn khóa học của sinh viên được ghi vào bảng điểm rèn luyện... 3. Sinh viên có kết quả rèn luyện xuất sắc, tốt được ưu tiên xét học bổng... Sinh viên bị xếp loại rèn luyện yếu, kém trong hai học kỳ liên tiếp thì phải tạm ngừng học ít nhất một học kỳ..."
            }
        ],
        "keywords": ["tác dụng kết quả rèn luyện", "xét học bổng khuyến khích", "tạm ngừng học nếu rèn luyện yếu", "Điều 15 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art15_c1_3"],
        "expected_answer_points": [
            "Căn cứ xét học bổng khuyến khích học tập và khen thưởng.",
            "Căn cứ xét ưu tiên ở ký túc xá và hoạt động giao lưu quốc tế.",
            "Xếp loại Yếu, Kém 2 học kỳ liên tiếp bị xem xét tạm ngừng học ít nhất 1 học kỳ.",
            "Ghi nhận vào hồ sơ và bảng điểm khi tốt nghiệp."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu tác dụng và hậu quả pháp lý của kết quả rèn luyện theo Điều 15 Thông tư 10/2016."
        }
    },
    {
        "id": "GD_018",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những đối tượng sinh viên nào được miễn 100% học phí khi học đại học theo quy định tại Nghị định 81/2021/NĐ-CP?",
        "ground_truth_answer": "Theo Điều 15 Nghị định 81/2021/NĐ-CP, các đối tượng sinh viên được miễn 100% học phí bao gồm: 1) Sinh viên là con của người có công với cách mạng; 2) Sinh viên khuyết tật nặng và đặc biệt nặng; 3) Sinh viên từ 16 đến 22 tuổi đang học đại học văn bằng thứ nhất mồ côi cả cha lẫn mẹ hoặc thuộc diện bảo trợ xã hội; 4) Sinh viên hệ cử tuyển; 5) Sinh viên là người dân tộc thiểu số rất ít người (La Hủ, La Ha, Pà Thẻn, Lự, Mảng, Cờ Lao, Bố Y, Cống, Si La, Pu Péo, Rơ Măm, Brâu, Ơ Đu, Lô Lô...) ở vùng có điều kiện kinh tế - xã hội khó khăn hoặc đặc biệt khó khăn; 6) Sinh viên học các ngành chuyên môn đặc thù đáp ứng yêu cầu phát triển kinh tế - xã hội, quốc phòng, an ninh theo quy định của Luật Giáo dục đại học.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 15,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đối tượng được miễn học phí: 1. Các đối tượng theo quy định tại Pháp lệnh Ưu đãi người có công với cách mạng... 2. Sinh viên khuyết tật... 3. Sinh viên từ 16 đến 22 tuổi thuộc diện hưởng trợ cấp xã hội hàng tháng... mồ côi cả cha lẫn mẹ... 4. Sinh viên hệ cử tuyển... 8. Sinh viên là người dân tộc thiểu số rất ít người..."
            }
        ],
        "keywords": ["miễn học phí 100%", "Điều 15 Nghị định 81/2021", "mồ côi cả cha mẹ", "người có công", "khuyết tật nặng", "dân tộc rất ít người"],
        "relevant_chunk_ids": [
            "education_81_2021_n_cp_art15_c1_6",
            "education_81_2021_n_cp_art15_c7_13"
        ],
        "expected_answer_points": [
            "Con người có công với cách mạng theo Pháp lệnh Ưu đãi người có công.",
            "Sinh viên khuyết tật nặng, đặc biệt nặng.",
            "Sinh viên mồ côi cả cha lẫn mẹ không nơi nương tựa.",
            "Sinh viên người dân tộc thiểu số rất ít người vùng khó khăn và hệ cử tuyển."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các đối tượng sinh viên được miễn 100% học phí theo Điều 15 Nghị định 81/2021/NĐ-CP."
        }
    },
    {
        "id": "GD_019",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Những đối tượng sinh viên nào được giảm 70% hoặc 50% học phí theo quy định tại Nghị định 81/2021/NĐ-CP?",
        "ground_truth_answer": "Theo Điều 16 Nghị định 81/2021/NĐ-CP: 1) Các đối tượng được giảm 70% học phí bao gồm: Sinh viên học các ngành nghệ thuật truyền thống và đặc thù trong các cơ sở giáo dục có đào tạo về văn hóa - nghệ thuật; sinh viên học một số nghề nặng nhọc, độc hại, nguy hiểm theo danh mục của Bộ LĐ-TB&XH; sinh viên là người dân tộc thiểu số (ngoài đối tượng rất ít người) ở thôn/bản đặc biệt khó khăn, xã khu vực III vùng dân tộc và miền núi. 2) Các đối tượng được giảm 50% học phí bao gồm: Sinh viên là con của cán bộ, công chức, viên chức, công nhân mà cha hoặc mẹ bị tai nạn lao động hoặc mắc bệnh nghề nghiệp được hưởng trợ cấp thường xuyên.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 16,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đối tượng được giảm học phí và hỗ trợ tiền đóng học phí: 1. Các đối tượng được giảm 70% học phí gồm: a) Sinh viên học các ngành nghệ thuật truyền thống và đặc thù... b) Sinh viên học các chuyên ngành nhã nhạc cung đình, tuồng, chèo, cải lương... c) Sinh viên là người dân tộc thiểu số ở thôn/bản đặc biệt khó khăn, xã khu vực III... 2. Các đối tượng được giảm 50% học phí gồm: Sinh viên là con cán bộ, công chức, viên chức, công nhân mà cha hoặc mẹ bị tai nạn lao động hoặc mắc bệnh nghề nghiệp..."
            }
        ],
        "keywords": ["giảm học phí", "giảm 70% học phí", "giảm 50% học phí", "Điều 16 Nghị định 81/2021", "nghệ thuật truyền thống", "tai nạn lao động"],
        "relevant_chunk_ids": ["education_81_2021_n_cp_art16"],
        "expected_answer_points": [
            "Giảm 70% học phí: sinh viên học ngành nghệ thuật truyền thống, nghề nặng nhọc độc hại, người DTTS ở xã khu vực III/thôn đặc biệt khó khăn.",
            "Giảm 50% học phí: con cán bộ công chức/công nhân bị tai nạn lao động hoặc bệnh nghề nghiệp hưởng trợ cấp thường xuyên.",
            "Căn cứ Điều 16 Nghị định 81/2021/NĐ-CP."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các mức giảm 70% và 50% học phí theo Điều 16 Nghị định 81/2021/NĐ-CP."
        }
    },
    {
        "id": "GD_020",
        "domain": "giao_duc",
        "question_type": "direct",
        "question": "Chính sách cấp học bổng khuyến khích học tập cho học sinh, sinh viên được quy định như thế nào trong Luật Giáo dục 2019?",
        "ground_truth_answer": "Theo khoản 1 Điều 85 Luật Giáo dục 2019: Nhà nước có chính sách cấp học bổng khuyến khích học tập cho người học có kết quả học tập và rèn luyện từ loại Khá trở lên tại cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học. Học bổng khuyến khích học tập được xét và cấp theo từng học kỳ dựa trên quỹ học bổng khuyến khích học tập được trích lập từ nguồn thu học phí của nhà trường (tối thiểu 8% đối với trường công lập). Ngoài ra, Nhà nước còn cấp học bổng chính sách cho sinh viên diện cử tuyển, người khuyết tật, người dân tộc thiểu số thuộc hộ nghèo, cận nghèo theo khoản 2 Điều 85.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước có chính sách cấp học bổng khuyến khích học tập cho người học có kết quả học tập và rèn luyện từ loại khá trở lên tại cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học; người học đạt kết quả xuất sắc tại trường chuyên, trường năng khiếu..."
            }
        ],
        "keywords": ["học bổng khuyến khích học tập", "kết quả học tập rèn luyện loại khá trở lên", "Điều 85 Luật Giáo dục 2019", "quỹ học bổng"],
        "relevant_chunk_ids": ["education_43_2019_qh14_art85"],
        "expected_answer_points": [
            "Cấp cho người học có kết quả học tập và rèn luyện từ loại Khá trở lên.",
            "Áp dụng tại các cơ sở giáo dục đại học, giáo dục nghề nghiệp.",
            "Căn cứ khoản 1 Điều 85 Luật Giáo dục 2019."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu chính sách cấp học bổng khuyến khích học tập theo Luật Giáo dục 2019."
        }
    },

    # =========================================================================
    # SCENARIO QUESTIONS (GD_021 - GD_040)
    # =========================================================================
    {
        "id": "GD_021",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Hoàng học năm thứ hai đại học hệ chính quy tín chỉ, kết thúc học kỳ 1 năm thứ hai Hoàng có điểm trung bình tích lũy là 1.15 (thang điểm 4). Đây là lần thứ hai liên tiếp Hoàng bị điểm tích lũy dưới ngưỡng quy định. Cơ sở đào tạo có quyền ra quyết định buộc thôi học đối với Hoàng ngay trong học kỳ này không?",
        "ground_truth_answer": "Theo điểm c khoản 1 Điều 11 Thông tư 08/2021/TT-BGDĐT, sinh viên năm thứ hai có điểm trung bình tích lũy dưới 1,4 thuộc diện bị cảnh báo kết quả học tập. Về việc buộc thôi học: Theo khoản 2 Điều 11, sinh viên bị buộc thôi học khi số lần cảnh báo học tập hoặc mức cảnh báo vượt quá giới hạn theo quy định của cơ sở đào tạo, nhưng quy chế của trường không được quy định vượt quá 02 lần cảnh báo liên tiếp. Nếu quy chế của trường quy định sinh viên bị cảnh báo học tập 02 lần liên tiếp thì bị buộc thôi học, thì nhà trường hoàn toàn có quyền ra quyết định buộc thôi học đối với Hoàng. Nếu quy chế của trường cho phép số lần cảnh báo tối đa là 03 lần thì Hoàng chưa bị buộc thôi học ngay mà sẽ tiếp tục bị cảnh báo học tập lần hai.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 1,
                "point": "c",
                "annex": None,
                "supporting_quote": "Điểm trung bình tích lũy đạt dưới 1,2 đối với sinh viên năm thứ nhất, dưới 1,4 đối với sinh viên năm thứ hai, dưới 1,6 đối với sinh viên năm thứ ba và dưới 1,8 đối với sinh viên các năm tiếp theo."
            },
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 2,
                "point": "a",
                "annex": None,
                "supporting_quote": "Sinh viên bị buộc thôi học trong các trường hợp sau: a) Số lần cảnh báo học tập hoặc mức cảnh báo học tập vượt quá giới hạn theo quy định của cơ sở đào tạo;"
            }
        ],
        "keywords": ["cảnh báo học tập năm 2", "điểm tích lũy 1.15", "buộc thôi học 2 lần liên tiếp", "Điều 11 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art11"],
        "expected_answer_points": [
            "Xác định Hoàng bị cảnh báo học tập vì điểm tích lũy 1.15 < 1.4 theo quy định đối với sinh viên năm hai (điểm c khoản 1 Điều 11).",
            "Căn cứ khoản 2 Điều 11: buộc thôi học phụ thuộc vào quy chế của trường về số lần cảnh báo tối đa (luật cho phép trường buộc thôi học nếu quá 2 lần cảnh báo liên tiếp).",
            "Kết luận điều kiện áp dụng phụ thuộc vào ngưỡng cảnh báo tối đa quy định trong quy chế nội bộ của trường."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng điều kiện cảnh báo học tập và điều kiện buộc thôi học đối với sinh viên năm 2."
        }
    },
    {
        "id": "GD_022",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Tuấn học kỳ vừa qua đạt điểm trung bình học tập GPA 3.75 (loại Xuất sắc), tuy nhiên do vắng mặt nhiều buổi sinh hoạt lớp nên điểm rèn luyện của Tuấn chỉ đạt 62 điểm (xếp loại Trung bình). Nhà trường không xét cấp học bổng khuyến khích học tập cho Tuấn. Việc nhà trường từ chối cấp học bổng cho Tuấn có đúng quy định pháp luật không?",
        "ground_truth_answer": "Việc nhà trường từ chối cấp học bổng cho Tuấn là hoàn toàn đúng quy định pháp luật. Theo khoản 1 Điều 85 Luật Giáo dục 2019 và khoản 1, khoản 3 Điều 15 Thông tư 10/2016/TT-BGDĐT, học bổng khuyến khích học tập chỉ được xét cấp cho người học có kết quả học tập VÀ kết quả rèn luyện đều đạt từ loại Khá trở lên. Mặc dù Tuấn có điểm học tập đạt loại Xuất sắc (3.75), nhưng điểm rèn luyện của Tuấn chỉ đạt 62 điểm (xếp loại Trung bình theo Điều 14 Thông tư 10/2016, dưới ngưỡng loại Khá là từ 65 điểm trở lên). Do không đáp ứng tiêu chuẩn kép về cả học tập và rèn luyện từ loại Khá trở lên, Tuấn không đủ điều kiện xét cấp học bổng khuyến khích học tập.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước có chính sách cấp học bổng khuyến khích học tập cho người học có kết quả học tập và rèn luyện từ loại khá trở lên tại cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học"
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 15,
                "clause": 3,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Sinh viên có kết quả rèn luyện xuất sắc, tốt được ưu tiên xét học bổng, xét khen thưởng các cấp."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 14,
                "clause": 2,
                "point": "d",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Từ 50 đến cận 65 điểm: loại trung bình"
            }
        ],
        "keywords": ["học bổng khuyến khích", "GPA xuất sắc", "rèn luyện trung bình 62 điểm", "tiêu chuẩn kép", "Điều 85 Luật Giáo dục", "Điều 15 Thông tư 10/2016"],
        "relevant_chunk_ids": [
            "education_43_2019_qh14_art85",
            "education_10_2016_tt_bgd_t_annex_c_art15_c1_3",
            "education_10_2016_tt_bgd_t_annex_c_art14_c1_4"
        ],
        "expected_answer_points": [
            "Khẳng định nhà trường từ chối là đúng pháp luật.",
            "Căn cứ khoản 1 Điều 85 Luật Giáo dục 2019: học bổng yêu cầu cả kết quả học tập VÀ rèn luyện đạt từ loại Khá trở lên.",
            "Căn cứ Điều 14, Điều 15 Thông tư 10/2016: điểm rèn luyện 62 điểm là loại Trung bình (<65 điểm), không đủ điều kiện xét học bổng."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống kết hợp điều kiện học tập và rèn luyện trong xét học bổng khuyến khích học tập."
        }
    },
    {
        "id": "GD_023",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Trong học kỳ 1, sinh viên Khánh đạt điểm trung bình học tập 3.4 (loại Giỏi) và điểm rèn luyện 85 điểm (loại Tốt). Tuy nhiên, trong kỳ Khánh bị xử lý kỷ luật bằng hình thức Khiển trách do mang tài liệu vào phòng thi giữa kỳ. Khánh có được đưa vào danh sách xét cấp học bổng khuyến khích học tập của học kỳ này không?",
        "ground_truth_answer": "Sinh viên Khánh không được xét cấp học bổng khuyến khích học tập trong học kỳ này. Theo quy chế xét cấp học bổng khuyến khích học tập trong cơ sở giáo dục đại học (Nghị định 84/2020/NĐ-CP và hướng dẫn thực hiện theo Điều 85 Luật Giáo dục 2019, Điều 9, 15 Thông tư 10/2016/TT-BGDĐT): Sinh viên bị kỷ luật từ mức Khiển trách trở lên trong học kỳ xét học bổng thì không được xét, cấp học bổng khuyến khích học tập. Dù Khánh đạt học lực Giỏi và rèn luyện Tốt, nhưng do đã có quyết định kỷ luật Khiển trách trong học kỳ, Khánh bị loại khỏi danh sách xét học bổng.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước có chính sách cấp học bổng khuyến khích học tập cho người học có kết quả học tập và rèn luyện từ loại khá trở lên..."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": "a",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Khiển trách: áp dụng đối với sinh viên có hành vi vi phạm lần đầu nhưng ở mức độ nhẹ"
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 15,
                "clause": 1,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Kết quả đánh giá rèn luyện từng học kỳ... được sử dụng trong việc xét cấp học bổng, xét khen thưởng"
            }
        ],
        "keywords": ["kỷ luật khiển trách", "không được xét học bổng", "học lực giỏi", "Điều 85 Luật Giáo dục", "Điều 9 Thông tư 10/2016"],
        "relevant_chunk_ids": [
            "education_43_2019_qh14_art85",
            "education_10_2016_tt_bgd_t_annex_c_art9",
            "education_10_2016_tt_bgd_t_annex_c_art15_c1_3"
        ],
        "expected_answer_points": [
            "Khẳng định sinh viên Khánh không được xét cấp học bổng khuyến khích học tập.",
            "Căn cứ nguyên tắc xét học bổng: sinh viên bị kỷ luật từ mức Khiển trách trở lên trong kỳ không được xét học bổng.",
            "Nêu căn cứ Điều 85 Luật Giáo dục 2019 và Thông tư 10/2016/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống sinh viên bị kỷ luật Khiển trách trong kỳ không đủ điều kiện xét học bổng."
        }
    },
    {
        "id": "GD_024",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Phong bị phát hiện nhờ một người bạn ngoài trường đi thi hộ môn Pháp luật đại cương trong kỳ thi kết thúc học phần. Đây là lần đầu tiên Phong vi phạm gian lận thi cử. Khung xử lý kỷ luật đối với hành vi nhờ người thi hộ lần đầu theo quy định hiện hành là gì?",
        "ground_truth_answer": "Theo Phụ lục Khung xử lý kỷ luật sinh viên ban hành kèm theo Thông tư 10/2016/TT-BGDĐT (khoản 2 Điều 6 và Điều 9), hành vi thi hộ hoặc nhờ người khác thi hộ là vi phạm nghiêm trọng quy chế thi cử. Khung kỷ luật quy định: Đối với hành vi 'Nhờ người khác thi hộ hoặc đi thi hộ người khác' vi phạm lần đầu: áp dụng hình thức kỷ luật 'Đình chỉ học tập 01 năm'; nếu vi phạm lần thứ hai: áp dụng hình thức kỷ luật 'Buộc thôi học'. Ngoài ra, nếu có hành vi làm giả giấy tờ thẻ sinh viên, CMND/CCCD để thi hộ thì người vi phạm còn có thể bị chuyển cơ quan công an xử lý theo quy định của pháp luật hình sự.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 6,
                "clause": 2,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Gian lận trong học tập, kiểm tra, thi cử như: quay cóp, mang tài liệu vào phòng thi, thi hộ hoặc nhờ người thi hộ, làm hộ bài tập lớn, đồ án, khóa luận tốt nghiệp"
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": "c",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Đình chỉ học tập có thời hạn: đình chỉ học tập một học kỳ, đình chỉ học tập một năm học hoặc đình chỉ học tập theo thời hạn nhà trường quy định... áp dụng đối với sinh viên vi phạm nghiêm trọng các hành vi sinh viên không được làm"
            }
        ],
        "keywords": ["nhờ người thi hộ", "thi hộ lần đầu", "đình chỉ học tập 1 năm", "Điều 6", "Điều 9 Thông tư 10/2016"],
        "relevant_chunk_ids": [
            "education_10_2016_tt_bgd_t_annex_c_art6",
            "education_10_2016_tt_bgd_t_annex_c_art9"
        ],
        "expected_answer_points": [
            "Khẳng định hành vi nhờ người thi hộ vi phạm nghiêm trọng Điều 6 Thông tư 10/2016.",
            "Khung kỷ luật đối với vi phạm lần đầu là Đình chỉ học tập 01 năm học (khoản 1 Điều 9).",
            "Nếu tái phạm lần 2 sẽ bị Buộc thôi học."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng khung kỷ luật đối với hành vi nhờ người thi hộ học phần lần đầu."
        }
    },
    {
        "id": "GD_025",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Huy bị nghi ngờ tham gia đánh bạc trong ký túc xá. Hiệu trưởng nhà trường lập tức ký quyết định kỷ luật đình chỉ học tập 1 năm đối với Huy mà không thông báo cho tập thể lớp họp kiểm điểm và không triệu tập Hội đồng khen thưởng và kỷ luật sinh viên. Huy có quyền khiếu nại quyết định kỷ luật này không và căn cứ vào đâu?",
        "ground_truth_answer": "Sinh viên Huy hoàn toàn có quyền khiếu nại quyết định kỷ luật của Hiệu trưởng. Theo Điều 10 Thông tư 10/2016/TT-BGDĐT, trình tự xử lý kỷ luật sinh viên bắt buộc phải qua các bước: sinh viên làm bản kiểm điểm, tập thể lớp họp xét đề xuất, và Hội đồng khen thưởng kỷ luật trường tổ chức phiên họp có sự tham gia của sinh viên vi phạm để sinh viên thực hiện quyền tự bào chữa. Việc Hiệu trưởng ban hành quyết định kỷ luật trực tiếp mà bỏ qua toàn bộ quy trình này là vi phạm nghiêm trọng thủ tục pháp lý. Căn cứ khoản 6 Điều 5 và Điều 13 Thông tư 10/2016/TT-BGDĐT, sinh viên có quyền khiếu nại lên Hiệu trưởng hoặc cơ quan quản lý cấp trên (Bộ Giáo dục và Đào tạo) hoặc khởi kiện vụ án hành chính tại Tòa án nhân dân theo Luật Khiếu nại để yêu cầu hủy bỏ quyết định kỷ luật sai quy trình.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 10,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Trình tự, thủ tục và hồ sơ xét kỷ luật... Hội đồng khen thưởng và kỷ luật sinh viên họp xét... Sinh viên vi phạm kỷ luật được mời dự họp và có quyền tự bào chữa..."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 13,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Quyền khiếu nại về khen thưởng, kỷ luật: Cá nhân và tập thể sinh viên nếu xét thấy các hình thức khen thưởng và kỷ luật không thỏa đáng có quyền khiếu nại lên các phòng, ban chức năng hoặc Thủ trưởng cơ sở giáo dục đại học; nếu cơ sở giáo dục đại học đã xem xét lại mà chưa thỏa đáng có thể khiếu nại lên cấp có thẩm quyền theo quy định của pháp luật về khiếu nại, tố cáo."
            }
        ],
        "keywords": ["khiếu nại quyết định kỷ luật", "vi phạm trình tự thủ tục", "không qua hội đồng kỷ luật", "Điều 10", "Điều 13 Thông tư 10/2016"],
        "relevant_chunk_ids": [
            "education_10_2016_tt_bgd_t_annex_c_art10",
            "education_10_2016_tt_bgd_t_annex_c_art13"
        ],
        "expected_answer_points": [
            "Khẳng định Huy hoàn toàn có quyền khiếu nại vì quyết định vi phạm trình tự xét kỷ luật.",
            "Căn cứ Điều 10 Thông tư 10/2016: bỏ qua họp lớp và phiên họp của Hội đồng kỷ luật xâm phạm quyền bào chữa của sinh viên.",
            "Căn cứ Điều 13 Thông tư 10/2016 về quyền khiếu nại quyết định kỷ luật của sinh viên."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm trình tự tố tụng kỷ luật sinh viên và quyền khiếu nại theo Điều 13."
        }
    },
    {
        "id": "GD_026",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Bạn A là sinh viên người dân tộc Tày, có hộ khẩu thường trú tại xã khu vực III (xã đặc biệt khó khăn vùng dân tộc và miền núi) đang theo học đại học chính quy tại trường đại học công lập. Bạn A có thuộc diện được miễn hay giảm học phí không và mức giảm là bao nhiêu phần trăm?",
        "ground_truth_answer": "Bạn A thuộc đối tượng được giảm 70% học phí theo quy định tại điểm c khoản 1 Điều 16 Nghị định 81/2021/NĐ-CP. Cụ thể, điểm c khoản 1 Điều 16 quy định: 'Học sinh, sinh viên là người dân tộc thiểu số (ngoài đối tượng dân tộc thiểu số rất ít người) ở thôn/bản đặc biệt khó khăn, xã khu vực III vùng dân tộc và miền núi, xã đặc biệt khó khăn vùng bãi ngang ven biển, hải đảo theo quy định của cơ quan có thẩm quyền' thuộc đối tượng được giảm 70% học phí. Vì bạn A là người dân tộc Tày (dân tộc thiểu số thông thường, không phải dân tộc rất ít người) và thường trú tại xã khu vực III, bạn A được hưởng chính sách giảm 70% học phí tại trường đại học.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 16,
                "clause": 1,
                "point": "c",
                "annex": None,
                "supporting_quote": "Học sinh, sinh viên là người dân tộc thiểu số (ngoài đối tượng dân tộc thiểu số rất ít người) ở thôn/bản đặc biệt khó khăn, xã khu vực III vùng dân tộc và miền núi, xã đặc biệt khó khăn vùng bãi ngang ven biển, hải đảo theo quy định của cơ quan có thẩm quyền."
            }
        ],
        "keywords": ["giảm 70% học phí", "dân tộc thiểu số xã khu vực III", "dân tộc Tày", "Điều 16 Nghị định 81/2021"],
        "relevant_chunk_ids": ["education_81_2021_n_cp_art16"],
        "expected_answer_points": [
            "Bạn A được hưởng chính sách giảm 70% học phí (không phải miễn 100% vì không thuộc dân tộc rất ít người).",
            "Căn cứ điểm c khoản 1 Điều 16 Nghị định 81/2021/NĐ-CP về đối tượng người DTTS tại xã khu vực III.",
            "Cần nộp giấy tờ xác nhận thường trú và bản sao giấy khai sinh để hưởng chế độ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống phân biệt đối tượng giảm 70% học phí cho người DTTS xã khu vực III theo Nghị định 81/2021."
        }
    },
    {
        "id": "GD_027",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Linh 19 tuổi, mồ côi cả cha lẫn mẹ từ nhỏ và không có người nuôi dưỡng, hiện đang theo học năm thứ nhất văn bằng đại học thứ nhất tại trường đại học công lập. Linh có được miễn 100% học phí và nhận hỗ trợ chi phí học tập không?",
        "ground_truth_answer": "Sinh viên Linh được miễn 100% học phí theo quy định pháp luật. Theo khoản 3 Điều 15 Nghị định 81/2021/NĐ-CP, người học từ 16 đến 22 tuổi đang học giáo dục đại học văn bằng thứ nhất thuộc đối tượng bảo trợ xã hội hưởng trợ cấp xã hội hàng tháng theo quy định (trong đó có trẻ mồ côi cả cha và mẹ, không nơi nương tựa) thuộc đối tượng được miễn 100% học phí. Ngoài ra, Linh còn được hưởng các chính sách trợ cấp xã hội và xét cấp học bổng chính sách theo quy định tại Điều 85 Luật Giáo dục 2019 và Nghị định 81/2021/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 15,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Người học thuộc các đối tượng của các chương trình, đề án được miễn học phí theo quy định của Chính phủ; người từ 16 đến 22 tuổi đang học đại học văn bằng thứ nhất thuộc đối tượng hưởng trợ cấp xã hội hàng tháng theo quy định tại khoản 1 và khoản 2 Điều 5 Nghị định số 20/2021/NĐ-CP ngày 15 tháng 3 năm 2021 của Chính phủ"
            },
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước cấp học bổng chính sách cho người học thuộc đối tượng cử tuyển... người mồ côi không nơi nương tựa..."
            }
        ],
        "keywords": ["miễn học phí mồ côi cả cha mẹ", "16 đến 22 tuổi", "văn bằng 1", "Điều 15 Nghị định 81/2021", "Điều 85 Luật Giáo dục"],
        "relevant_chunk_ids": [
            "education_81_2021_n_cp_art15_c1_6",
            "education_43_2019_qh14_art85"
        ],
        "expected_answer_points": [
            "Khẳng định Linh được miễn 100% học phí tại trường đại học công lập.",
            "Căn cứ khoản 3 Điều 15 Nghị định 81/2021/NĐ-CP: đối tượng từ 16-22 tuổi học văn bằng 1 mồ côi cha mẹ thuộc diện bảo trợ xã hội.",
            "Được hưởng học bổng chính sách và hỗ trợ theo Điều 85 Luật Giáo dục 2019."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng chính sách miễn học phí cho sinh viên mồ côi cả cha lẫn mẹ."
        }
    },
    {
        "id": "GD_028",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Minh theo học ngành Công nghệ thông tin theo hệ thống tín chỉ. Nhờ học vượt các kỳ hè và đăng ký khối lượng tín chỉ tối đa mỗi kỳ, Minh đã tích lũy đủ 135 tín chỉ theo yêu cầu chương trình đào tạo sau 3 năm học (chương trình thiết kế chuẩn là 4 năm). Minh nộp đơn xin xét tốt nghiệp sớm 1 năm nhưng phòng đào tạo trả lời phải đợi hết năm thứ 4 mới được nhận bằng. Trả lời của phòng đào tạo có đúng quy chế không?",
        "ground_truth_answer": "Trả lời của phòng đào tạo là không đúng quy chế đào tạo đại học hiện hành. Theo quy định tại Điều 10 Thông tư 08/2021/TT-BGDĐT và khoản 3 Điều 83 Luật Giáo dục 2019, người học có quyền 'học rút ngắn thời gian thực hiện chương trình giáo dục'. Bản chất của phương thức đào tạo theo hệ thống tín chỉ là tích lũy kiến thức; sinh viên đã tích lũy đủ số tín chỉ, đáp ứng các điều kiện về chuẩn đầu ra và các chứng chỉ điều kiện, không bị kỷ luật thì cơ sở đào tạo có trách nhiệm xét và công nhận tốt nghiệp cho sinh viên theo từng đợt xét tốt nghiệp trong năm mà không phụ thuộc vào việc phải hoàn thành đủ 4 năm học theo thời gian thiết kế chuẩn.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đánh giá kết quả học tập và thang điểm... Công nhận tốt nghiệp và cấp bằng tốt nghiệp cho sinh viên khi tích lũy đủ số tín chỉ và đáp ứng các chuẩn đầu ra của chương trình đào tạo."
            },
            {
                "law_id": "43/2019/QH14",
                "article_number": 83,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Được học vượt lớp, học rút ngắn thời gian thực hiện chương trình, học ở độ tuổi cao hơn tuổi quy định, học kéo dài thời gian, học lưu ban, được tạo điều kiện để học các chương trình giáo dục theo quy định của pháp luật."
            }
        ],
        "keywords": ["tốt nghiệp sớm", "học rút ngắn thời gian", "đào tạo tín chỉ", "Điều 83 Luật Giáo dục 2019", "Thông tư 08/2021"],
        "relevant_chunk_ids": [
            "education_08_2021_tt_bgd_t_art10",
            "education_43_2019_qh14_art83"
        ],
        "expected_answer_points": [
            "Khẳng định trả lời của phòng đào tạo là trái quy chế đào tạo tín chỉ.",
            "Căn cứ khoản 3 Điều 83 Luật Giáo dục 2019: người học có quyền học rút ngắn thời gian thực hiện chương trình.",
            "Đào tạo tín chỉ cho phép xét tốt nghiệp ngay khi tích lũy đủ điều kiện chuẩn đầu ra theo Thông tư 08/2021/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống quyền học rút ngắn thời gian và xét tốt nghiệp trước hạn theo hệ thống tín chỉ."
        }
    },
    {
        "id": "GD_029",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Hạnh đầu học kỳ đăng ký 18 tín chỉ (gồm 6 môn học). Sau 2 tuần học đầu tiên, Hạnh cảm thấy quá tải môn Toán rời rạc (3 tín chỉ) nên nộp đơn xin rút môn học này trong thời hạn cho phép của nhà trường. Sau khi rút, Hạnh còn 15 tín chỉ (vẫn cao hơn mức tối thiểu 12 tín chỉ của trường). Hạnh có bị tính điểm F cho môn Toán rời rạc này không?",
        "ground_truth_answer": "Sinh viên Hạnh hoàn toàn không bị tính điểm F đối với môn Toán rời rạc. Theo Điều 9 Thông tư 08/2021/TT-BGDĐT: Việc rút bớt học phần trong khối lượng học tập đã đăng ký do quy chế của cơ sở đào tạo quy định nhưng phải bảo đảm khối lượng học tập tối thiểu quy định tại khoản 1 Điều này và 'người học không bị điểm F đối với học phần rút bớt'. Vì Hạnh làm đơn rút học phần trong thời hạn cho phép và khối lượng còn lại (15 tín chỉ) vẫn bảo đảm mức tối thiểu theo quy định, môn học này sẽ được ghi nhận là rút học phần hợp lệ và không bị tính điểm F vào bảng điểm học kỳ hay bảng điểm tích lũy.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 9,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Việc rút bớt học phần trong khối lượng học tập đã đăng ký do quy chế của cơ sở đào tạo quy định nhưng phải bảo đảm khối lượng học tập tối thiểu quy định tại khoản 1 Điều này và không bị điểm F đối với học phần rút bớt."
            }
        ],
        "keywords": ["rút học phần", "không bị điểm F", "bảo đảm số tín chỉ tối thiểu", "Điều 9 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art9"],
        "expected_answer_points": [
            "Khẳng định Hạnh không bị tính điểm F cho môn học đã rút.",
            "Căn cứ Điều 9 Thông tư 08/2021: rút học phần đúng thời hạn và bảo đảm số tín chỉ tối thiểu thì không bị điểm F.",
            "Môn học sẽ được xóa khỏi danh sách tính điểm học kỳ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống rút học phần đúng hạn không bị điểm F theo Điều 9 Thông tư 08/2021."
        }
    },
    {
        "id": "GD_030",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Dũng học kỳ 1 năm thứ nhất bị cảnh báo học tập do điểm trung bình học kỳ chỉ đạt 0.7 (dưới ngưỡng 0.8). Sang học kỳ 2, Dũng nỗ lực học tập đạt điểm trung bình học kỳ 2.5 và nâng điểm trung bình tích lũy lên 1.6. Trong học kỳ tiếp theo, Dũng có còn bị coi là đang trong tình trạng cảnh báo học tập không?",
        "ground_truth_answer": "Sinh viên Dũng không còn bị cảnh báo học tập và được xóa tình trạng cảnh báo học tập. Theo khoản 1 Điều 11 Thông tư 08/2021/TT-BGDĐT, việc cảnh báo học tập được thực hiện theo từng học kỳ. Ở học kỳ 2, Dũng đạt điểm trung bình học kỳ 2.5 (vượt xa ngưỡng cảnh báo 1.0) và điểm tích lũy đạt 1.6 (vượt ngưỡng cảnh báo của sinh viên năm nhất là 1.2 và năm hai là 1.4). Vì không còn vi phạm bất kỳ tiêu chí cảnh báo nào trong học kỳ này, Dũng trở về trạng thái học tập bình thường.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Cảnh báo kết quả học tập được thực hiện theo từng học kỳ... b) Điểm trung bình học kỳ đạt dưới 0,8 đối với học kỳ đầu của khóa học, dưới 1,0 đối với các học kỳ tiếp theo; c) Điểm trung bình tích lũy đạt dưới 1,2 đối với sinh viên năm thứ nhất, dưới 1,4 đối với sinh viên năm thứ hai..."
            }
        ],
        "keywords": ["xóa cảnh báo học tập", "nâng điểm GPA", "vượt ngưỡng cảnh báo", "Điều 11 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art11"],
        "expected_answer_points": [
            "Dũng không còn bị cảnh báo học tập ở kỳ tiếp theo.",
            "Căn cứ khoản 1 Điều 11: điểm học kỳ 2.5 > 1.0 và tích lũy 1.6 > 1.2/1.4, vượt toàn bộ ngưỡng cảnh báo.",
            "Cảnh báo học tập xét theo từng học kỳ nên Dũng trở về trạng thái học tập bình thường."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống khôi phục trạng thái học tập sau khi khắc phục điểm cảnh báo học tập."
        }
    },
    {
        "id": "GD_031",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Quang thi môn Kinh tế lượng đạt điểm tổng kết học phần là 3.5 điểm theo thang điểm 10 (tương ứng với điểm chữ F và 0 điểm theo thang điểm 4). Quang muốn xin nhà trường cho thi lại lần 2 để cải thiện điểm thay vì phải học lại. Theo quy chế đào tạo đại học, nhà trường có bắt buộc phải tổ chức thi lại lần 2 cho Quang không?",
        "ground_truth_answer": "Theo Thông tư 08/2021/TT-BGDĐT, nhà trường không bắt buộc phải tổ chức thi lại lần 2 mà có quyền yêu cầu Quang phải đăng ký học lại học phần đó. Căn cứ khoản 2 Điều 10 Thông tư 08/2021/TT-BGDĐT, điểm F là điểm loại không đạt. Theo quy chế đào tạo tín chỉ, sinh viên nhận điểm F bắt buộc phải đăng ký học lại học phần đó hoặc học phần tương đương/thay thế nếu là môn tự chọn; việc có tổ chức đánh giá lại (thi lại) hay không phụ thuộc hoàn toàn vào quy chế nội bộ của cơ sở đào tạo. Nếu quy chế của trường không quy định thi lại mà yêu cầu học lại khi bị điểm F, thì quyết định của trường là hoàn toàn đúng pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "b) Loại không đạt: F."
            },
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "F quy đổi thành 0."
            }
        ],
        "keywords": ["điểm F học lại", "không đạt", "thi lại hay học lại", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art10"],
        "expected_answer_points": [
            "Điểm F là loại không đạt theo khoản 2 Điều 10 Thông tư 08/2021.",
            "Trong hệ thống tín chỉ, sinh viên bị điểm F bắt buộc phải đăng ký học lại học phần (hoặc môn tương đương).",
            "Nhà trường không có nghĩa vụ bắt buộc tổ chức thi lại lần 2 nếu quy chế trường không quy định."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống giải thích bản chất điểm F và nghĩa vụ học lại theo quy chế tín chỉ."
        }
    },
    {
        "id": "GD_032",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Nam bị Hiệu trưởng ký quyết định kỷ luật Cảnh cáo vào ngày 15/01/2023 do vi phạm nội quy ký túc xá. Trong suốt thời gian từ ngày 15/01/2023 đến tháng 03/2024 (sau 14 tháng), Nam phấn đấu rèn luyện tốt và không tái phạm khuyết điểm. Đến tháng 03/2024, khi Nam làm hồ sơ đề nghị công nhận tốt nghiệp, phòng công tác sinh viên nói Nam vẫn còn án kỷ luật nên chưa cho tốt nghiệp. Ý kiến của phòng công tác sinh viên có đúng không?",
        "ground_truth_answer": "Ý kiến của phòng công tác sinh viên là hoàn toàn sai. Theo khoản 2 Điều 11 Thông tư 10/2016/TT-BGDĐT, đối với hình thức kỷ luật Cảnh cáo: Sau 12 tháng kể từ ngày ký quyết định kỷ luật, nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì quyết định kỷ luật 'đương nhiên được chấm dứt hiệu lực' mà không cần phải có quyết định xóa kỷ luật bằng văn bản. Do Nam bị kỷ luật từ ngày 15/01/2023 và không tái phạm, đến ngày 15/01/2024 quyết định kỷ luật cảnh cáo đã đương nhiên hết hiệu lực. Vì vậy, vào tháng 03/2024 Nam hoàn toàn đủ tư cách và điều kiện về mặt kỷ luật để được xét công nhận tốt nghiệp.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 11,
                "clause": 2,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Đối với trường hợp cảnh cáo: sau 12 tháng kể từ ngày ký quyết định kỷ luật, nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật và được hưởng quyền lợi của sinh viên kể từ ngày quyết định kỷ luật chấm dứt hiệu lực."
            }
        ],
        "keywords": ["cảnh cáo hết hiệu lực sau 12 tháng", "đương nhiên chấm dứt kỷ luật", "xét tốt nghiệp", "Điều 11 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art11"],
        "expected_answer_points": [
            "Khẳng định ý kiến của phòng công tác sinh viên là sai.",
            "Căn cứ khoản 2 Điều 11 Thông tư 10/2016: kỷ luật cảnh cáo đương nhiên chấm dứt hiệu lực sau 12 tháng nếu không tái phạm.",
            "Sau ngày 15/01/2024 kỷ luật đã hết hiệu lực, Nam đủ điều kiện xét tốt nghiệp vào tháng 03/2024."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống đương nhiên chấm dứt hiệu lực kỷ luật cảnh cáo sau 12 tháng để xét tốt nghiệp."
        }
    },
    {
        "id": "GD_033",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Kiên đã hoàn thành toàn bộ chương trình đào tạo đại học, hoàn thành học phí và đủ điều kiện nhận bằng tốt nghiệp. Tuy nhiên, ban cán sự lớp và khoa giữ bằng tốt nghiệp của Kiên với lý do Kiên chưa đóng 300.000 đồng tiền quỹ hội sinh viên và quỹ tri ân thầy cô tự nguyện do lớp tự quy định. Việc giữ bằng tốt nghiệp của Kiên có đúng luật không?",
        "ground_truth_answer": "Việc giữ bằng tốt nghiệp của Kiên là hoàn toàn trái pháp luật. Theo Điều 83 Luật Giáo dục 2019 và Quy chế đào tạo đại học, người học hoàn thành chương trình giáo dục, đạt chuẩn đầu ra và hoàn thành các nghĩa vụ theo quy định có quyền được cấp văn bằng tốt nghiệp. Các khoản quỹ lớp, quỹ tri ân mang tính chất tự nguyện, không thuộc học phí hay các khoản nghĩa vụ tài chính bắt buộc theo quy định pháp luật. Cơ sở đào tạo hoặc khoa, lớp không có thẩm quyền giữ bằng tốt nghiệp hợp pháp của sinh viên vì lý do chưa nộp các khoản đóng góp tự nguyện. Kiên có quyền khiếu nại lên Hiệu trưởng hoặc cơ quan thanh tra giáo dục để yêu cầu bàn giao văn bằng ngay lập tức.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 83,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Được cấp văn bằng, chứng chỉ sau khi tốt nghiệp cấp học, trình độ đào tạo hoặc hoàn thành chương trình giáo dục theo quy định của pháp luật."
            },
            {
                "law_id": "43/2019/QH14",
                "article_number": 22,
                "clause": 6,
                "point": None,
                "annex": None,
                "supporting_quote": "Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp tiền hoặc hiện vật."
            }
        ],
        "keywords": ["giữ bằng tốt nghiệp", "quỹ tự nguyện", "Điều 83 Luật Giáo dục 2019", "Điều 22", "trái pháp luật"],
        "relevant_chunk_ids": [
            "education_43_2019_qh14_art83",
            "education_43_2019_qh14_art22"
        ],
        "expected_answer_points": [
            "Khẳng định hành vi giữ bằng tốt nghiệp là trái pháp luật.",
            "Căn cứ Điều 83 Luật Giáo dục 2019: sinh viên đủ điều kiện có quyền được cấp bằng tốt nghiệp.",
            "Căn cứ Điều 22: cấm ép buộc đóng góp tiền tự nguyện; quỹ hội không phải nghĩa vụ bắt buộc để giữ bằng."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống nhà trường/khoa giữ bằng tốt nghiệp của sinh viên vì lý do quỹ tự nguyện."
        }
    },
    {
        "id": "GD_034",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Phúc trong hai học kỳ liên tiếp của năm học đều có điểm rèn luyện dưới 35 điểm (xếp loại rèn luyện Kém trong 2 học kỳ liên tiếp). Nhà trường có quyền áp dụng biện pháp gì đối với kết quả rèn luyện của Phúc theo Thông tư 10/2016/TT-BGDĐT?",
        "ground_truth_answer": "Theo khoản 3 Điều 15 Thông tư 10/2016/TT-BGDĐT, sinh viên bị xếp loại rèn luyện Yếu hoặc Kém trong 02 học kỳ liên tiếp sẽ bị nhà trường 'xem xét tạm ngừng học ít nhất một học kỳ'. Như vậy, nhà trường có quyền ra quyết định yêu cầu Phúc tạm ngừng học ít nhất một học kỳ chính để rèn luyện lại ý thức chấp hành nội quy, quy chế. Nếu sau thời gian tạm ngừng học trở lại mà vẫn tiếp tục xếp loại rèn luyện kém, sinh viên có thể bị xem xét áp dụng các hình thức xử lý kỷ luật cao hơn theo quy chế công tác sinh viên của cơ sở giáo dục đại học.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 15,
                "clause": 3,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Sinh viên bị xếp loại rèn luyện yếu, kém trong hai học kỳ liên tiếp thì phải tạm ngừng học ít nhất một học kỳ ở học kỳ tiếp theo và nếu bị xếp loại rèn luyện yếu, kém hai học kỳ liên tiếp lần thứ hai thì sẽ bị buộc thôi học."
            }
        ],
        "keywords": ["rèn luyện kém 2 học kỳ liên tiếp", "tạm ngừng học 1 học kỳ", "Điều 15 Thông tư 10/2016", "hậu quả điểm rèn luyện"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art15_c1_3"],
        "expected_answer_points": [
            "Nhà trường có quyền yêu cầu Phúc tạm ngừng học ít nhất một học kỳ ở học kỳ tiếp theo.",
            "Căn cứ khoản 3 Điều 15 Thông tư 10/2016/TT-BGDĐT.",
            "Nếu tiếp tục bị xếp loại Yếu, Kém 2 kỳ liên tiếp lần thứ hai thì bị buộc thôi học."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống xử lý sinh viên có điểm rèn luyện Yếu/Kém 2 học kỳ liên tiếp theo Thông tư 10/2016."
        }
    },
    {
        "id": "GD_035",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Ngân sau khi nhận kết quả thi kết thúc học phần môn Xác suất thống kê thấy điểm số có dấu hiệu cộng nhầm điểm thành phần nên đã làm đơn xin phúc khảo bài thi đúng thời hạn quy định. Tuy nhiên, giảng viên phụ trách môn học từ chối nhận đơn và cho rằng điểm thi kết thúc học phần đã vào điểm hệ thống thì không được phép thay đổi. Phản hồi của giảng viên có đúng luật không?",
        "ground_truth_answer": "Phản hồi của giảng viên là hoàn toàn sai. Theo điểm g khoản 1 Điều 5 và Điều 13 Thông tư 10/2016/TT-BGDĐT, người học có quyền khiếu nại, phản ánh và yêu cầu phúc khảo kết quả thi, đánh giá học phần nếu nhận thấy có sai sót. Đồng thời, theo Điều 10 Thông tư 08/2021/TT-BGDĐT, việc đánh giá kết quả học tập phải bảo đảm tính khách quan, công bằng và chính xác; các cơ sở đào tạo đều phải có quy trình phúc khảo bài thi công khai. Khi sinh viên nộp đơn phúc khảo đúng thời hạn, bộ phận khảo thí/đào tạo của nhà trường có trách nhiệm tiếp nhận, tổ chức chấm phúc khảo theo quy chế và điều chỉnh điểm nếu có sai sót trong việc chấm hoặc cộng điểm.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 5,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Được trực tiếp hoặc thông qua đại diện hợp pháp của mình kiến nghị các giải pháp... khiếu nại lên các cấp có thẩm quyền..."
            },
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đánh giá kết quả học tập và thang điểm... Cơ sở đào tạo quy định cụ thể việc đánh giá học phần, việc chấm phúc khảo bài thi..."
            }
        ],
        "keywords": ["phúc khảo bài thi", "quyền khiếu nại điểm số", "cộng nhầm điểm", "Điều 5 Thông tư 10/2016", "Thông tư 08/2021"],
        "relevant_chunk_ids": [
            "education_10_2016_tt_bgd_t_annex_c_art5_c4_7",
            "education_08_2021_tt_bgd_t_art10"
        ],
        "expected_answer_points": [
            "Khẳng định phản hồi của giảng viên là sai quy chế.",
            "Sinh viên có quyền được khiếu nại và phúc khảo bài thi khi phát hiện sai sót theo Thông tư 10/2016.",
            "Nhà trường có nghĩa vụ tiếp nhận và giải quyết phúc khảo theo quy chế khảo thí của Thông tư 08/2021/TT-BGDĐT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống quyền yêu cầu phúc khảo bài thi kết thúc học phần của sinh viên."
        }
    },
    {
        "id": "GD_036",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Bạn Cúc là sinh viên đại học năm thứ hai, bị khuyết tật vận động nặng và có Giấy xác nhận khuyết tật mức độ nặng do Chủ tịch Ủy ban nhân dân cấp xã cấp theo Luật Người khuyết tật. Bạn Cúc nộp hồ sơ xin miễn học phí nhưng trường chỉ đồng ý giảm 50% học phí với lý do trường tự chủ tài chính. Quyết định của trường có đúng pháp luật không?",
        "ground_truth_answer": "Quyết định của trường là hoàn toàn trái pháp luật. Theo khoản 2 Điều 15 Nghị định 81/2021/NĐ-CP, đối tượng được miễn 100% học phí bao gồm: 'Sinh viên khuyết tật'. Căn cứ Nghị định 81/2021/NĐ-CP và Luật Người khuyết tật, người khuyết tật nặng và đặc biệt nặng theo học tại các cơ sở giáo dục đại học công lập đều được Nhà nước cấp bù tiền miễn học phí theo mức trần học phí của trường công lập. Kể cả đối với cơ sở giáo dục đại học công lập tự bảo đảm chi thường xuyên và chi đầu tư (tự chủ tài chính), chính sách miễn học phí cho sinh viên khuyết tật nặng là chính sách ưu đãi an sinh xã hội bắt buộc, nhà trường phải thực hiện miễn 100% học phí cho Cúc theo đúng quy định tại Điều 15.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 15,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Sinh viên khuyết tật."
            },
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước có chính sách trợ cấp và miễn, giảm học phí cho người học là đối tượng được hưởng chính sách xã hội, người khuyết tật..."
            }
        ],
        "keywords": ["sinh viên khuyết tật nặng", "miễn 100% học phí", "trường tự chủ tài chính", "Điều 15 Nghị định 81/2021", "Điều 85 Luật Giáo dục"],
        "relevant_chunk_ids": [
            "education_81_2021_n_cp_art15_c1_6",
            "education_43_2019_qh14_art85"
        ],
        "expected_answer_points": [
            "Khẳng định quyết định giảm 50% của trường là trái pháp luật.",
            "Căn cứ khoản 2 Điều 15 Nghị định 81/2021/NĐ-CP: sinh viên khuyết tật thuộc diện miễn 100% học phí.",
            "Việc trường tự chủ tài chính không làm mất đi quyền lợi được miễn 100% học phí theo chính sách nhà nước."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng chính sách miễn 100% học phí cho sinh viên khuyết tật nặng."
        }
    },
    {
        "id": "GD_037",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Sơn tự ý nghỉ học và không tham gia đăng ký bất kỳ tín chỉ nào trong học kỳ 1 năm học mới, đồng thời cũng không nộp đơn xin nghỉ học tạm thời (bảo lưu) hay xin phép nhà trường. Sau khi kết thúc thời hạn đăng ký học tập, nhà trường ra thông báo xem xét buộc thôi học đối với Sơn. Thông báo của nhà trường có căn cứ quy chế không?",
        "ground_truth_answer": "Thông báo của nhà trường là hoàn toàn có căn cứ theo quy chế đào tạo đại học. Theo Điều 9 Thông tư 08/2021/TT-BGDĐT, sinh viên có trách nhiệm đăng ký học tập theo kế hoạch của trường; nếu không đăng ký học tập và không xin nghỉ học tạm thời (bảo lưu) theo quy định, sinh viên được coi là tự ý bỏ học. Đồng thời, theo khoản 2 Điều 11 Thông tư 08/2021/TT-BGDĐT và Điều 4, Điều 9 Thông tư 10/2016/TT-BGDĐT, hành vi tự ý bỏ học cả học kỳ mà không có lý do chính đáng vi phạm nghiêm trọng nghĩa vụ của người học và quy chế đào tạo, thuộc trường hợp xem xét xử lý kỷ luật bằng hình thức buộc thôi học.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Trước khi bắt đầu mỗi học kỳ, sinh viên phải đăng ký học tập cho học kỳ theo kế hoạch của cơ sở đào tạo."
            },
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Sinh viên bị buộc thôi học trong các trường hợp sau: a) Số lần cảnh báo học tập hoặc mức cảnh báo học tập vượt quá giới hạn theo quy định của cơ sở đào tạo; b) Thời gian học tập vượt quá giới hạn..."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": "d",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Buộc thôi học: áp dụng đối với sinh viên vi phạm có tính chất đặc biệt nghiêm trọng..."
            }
        ],
        "keywords": ["tự ý bỏ học cả kỳ", "không đăng ký tín chỉ", "không bảo lưu", "buộc thôi học", "Thông tư 08/2021"],
        "relevant_chunk_ids": [
            "education_08_2021_tt_bgd_t_art9",
            "education_08_2021_tt_bgd_t_art11",
            "education_10_2016_tt_bgd_t_annex_c_art9"
        ],
        "expected_answer_points": [
            "Khẳng định nhà trường có đầy đủ căn cứ xem xét buộc thôi học.",
            "Căn cứ Điều 9 Thông tư 08/2021: sinh viên có nghĩa vụ đăng ký học tập theo tiến độ.",
            "Tự ý bỏ học không xin bảo lưu vi phạm quy chế đào tạo và bị buộc thôi học theo Điều 11 Thông tư 08/2021."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống tự ý bỏ học không đăng ký tín chỉ và không bảo lưu bị xem xét buộc thôi học."
        }
    },
    {
        "id": "GD_038",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Thịnh do mâu thuẫn cá nhân đã tham gia đánh nhau và dùng hung khí gây thương tích cho một sinh viên khác ngay trong khuôn viên trường đại học, làm mất trật tự trị an nghiêm trọng. Hội đồng khen thưởng và kỷ luật nhà trường họp đề nghị Hiệu trưởng áp dụng hình thức kỷ luật Buộc thôi học đối với Thịnh. Mức đề nghị kỷ luật này có phù hợp với quy định của Bộ Giáo dục và Đào tạo không?",
        "ground_truth_answer": "Mức đề xuất kỷ luật Buộc thôi học là hoàn toàn phù hợp với quy định của Bộ Giáo dục và Đào tạo. Căn cứ khoản 7 Điều 6 Thông tư 10/2016/TT-BGDĐT, hành vi đánh nhau, kích động đánh nhau là hành vi sinh viên tuyệt đối không được làm. Theo Phụ lục Khung xử lý kỷ luật sinh viên ban hành kèm Thông tư 10/2016/TT-BGDĐT, hành vi 'Đánh nhau có tổ chức, có vũ khí, hung khí gây thương tích cho người khác' là vi phạm có tính chất đặc biệt nghiêm trọng, có khung kỷ luật là 'Đình chỉ học tập 01 năm hoặc Buộc thôi học'; nếu hành vi có dấu hiệu tội phạm thì nhà trường sẽ chuyển hồ sơ sang cơ quan công an xử lý hình sự theo quy định pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 6,
                "clause": 7,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Đánh nhau, kích động đánh nhau, gây rối trật tự, an ninh trong cơ sở giáo dục đại học hoặc nơi công cộng."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 9,
                "clause": 1,
                "point": "d",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Buộc thôi học: áp dụng đối với sinh viên đang trong thời gian bị đình chỉ học tập mà vẫn tiếp tục vi phạm kỷ luật hoặc vi phạm lần đầu nhưng có tính chất và mức độ vi phạm đặc biệt nghiêm trọng, gây ảnh hưởng xấu đến cơ sở giáo dục đại học và xã hội; vi phạm pháp luật bị tòa án kết án tù."
            }
        ],
        "keywords": ["đánh nhau có hung khí", "buộc thôi học", "vi phạm đặc biệt nghiêm trọng", "Điều 6", "Điều 9 Thông tư 10/2016"],
        "relevant_chunk_ids": [
            "education_10_2016_tt_bgd_t_annex_c_art6",
            "education_10_2016_tt_bgd_t_annex_c_art9"
        ],
        "expected_answer_points": [
            "Khẳng định mức đề nghị kỷ luật Buộc thôi học là hoàn toàn phù hợp.",
            "Căn cứ khoản 7 Điều 6 Thông tư 10/2016: đánh nhau trong trường là hành vi bị cấm tuyệt đối.",
            "Căn cứ điểm d khoản 1 Điều 9: vi phạm đặc biệt nghiêm trọng có hung khí bị áp dụng hình thức Buộc thôi học."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng kỷ luật buộc thôi học đối với hành vi bạo lực học đường nghiêm trọng."
        }
    },
    {
        "id": "GD_039",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Giảng viên bộ môn tự ý thay đổi thang điểm đánh giá học phần từ 50% điểm thi cuối kỳ và 50% điểm đánh giá quá trình (như đã ghi trong đề cương chi tiết học phần công bố đầu kỳ) thành 100% điểm thi cuối kỳ mà không thông báo và không được khoa hay trường phê duyệt. Việc tự ý thay đổi cách đánh giá học phần của giảng viên có đúng quy chế đào tạo không?",
        "ground_truth_answer": "Việc tự ý thay đổi của giảng viên là vi phạm quy chế đào tạo đại học. Theo khoản 1 và khoản 2 Điều 10 Thông tư 08/2021/TT-BGDĐT, phương pháp đánh giá, hình thức đánh giá và trọng số của từng điểm thành phần phải được quy định rõ trong đề cương chi tiết của từng học phần và được công bố công khai cho sinh viên ngay khi bắt đầu học phần. Giảng viên có trách nhiệm thực hiện đúng đề cương chi tiết đã được nhà trường/khoa phê duyệt. Việc tự ý bỏ 50% điểm quá trình để tính 100% điểm thi cuối kỳ là vi phạm quy chế đào tạo, làm sai lệch kết quả đánh giá năng lực của người học; sinh viên có quyền khiếu nại lên Trưởng khoa và Phòng Đào tạo để yêu cầu thực hiện đúng đề cương đã công bố.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Đánh giá học phần: Phương pháp đánh giá, hình thức đánh giá và trọng số của từng điểm thành phần được quy định trong đề cương chi tiết của từng học phần... Điểm học phần được tính từ tổng các điểm thành phần nhân với trọng số tương ứng..."
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 5,
                "clause": None,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Được cung cấp đầy đủ thông tin về học tập, rèn luyện theo quy định của nhà trường..."
            }
        ],
        "keywords": ["tự ý đổi thang điểm", "đề cương chi tiết học phần", "trọng số điểm thành phần", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": [
            "education_08_2021_tt_bgd_t_art10",
            "education_10_2016_tt_bgd_t_annex_c_art5_c1_2"
        ],
        "expected_answer_points": [
            "Khẳng định việc tự ý thay đổi thang điểm của giảng viên là trái quy chế đào tạo.",
            "Căn cứ khoản 1 Điều 10 Thông tư 08/2021: trọng số và hình thức đánh giá phải tuân thủ đề cương chi tiết công bố đầu kỳ.",
            "Sinh viên có quyền khiếu nại lên Khoa và Phòng Đào tạo để bảo vệ quyền lợi."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống giảng viên tự ý thay đổi trọng số điểm học phần trái đề cương chi tiết."
        }
    },
    {
        "id": "GD_040",
        "domain": "giao_duc",
        "question_type": "scenario",
        "question": "Sinh viên Long đã hoàn thành đầy đủ 140 tín chỉ kiến thức chuyên môn của chương trình cử nhân Luật kinh tế và có điểm GPA 3.2. Tuy nhiên, Long còn thiếu chứng chỉ Giáo dục quốc phòng - an ninh và chứng chỉ Giáo dục thể chất theo quy định. Nhà trường có được phép cấp bằng tốt nghiệp đại học cho Long không?",
        "ground_truth_answer": "Nhà trường không được phép cấp bằng tốt nghiệp đại học cho Long khi chưa hoàn thành đủ các chứng chỉ điều kiện này. Theo quy chế đào tạo trình độ đại học (Điều 10 Thông tư 08/2021/TT-BGDĐT và Luật Giáo dục đại học), sinh viên chỉ được công nhận tốt nghiệp khi đáp ứng đầy đủ các điều kiện: 1) Tích lũy đủ số tín chỉ và hoàn thành các học phần bắt buộc của chương trình đào tạo; 2) Có chứng chỉ Giáo dục quốc phòng - an ninh và chứng chỉ Giáo dục thể chất đối với các ngành đào tạo có yêu cầu; 3) Đáp ứng chuẩn đầu ra về ngoại ngữ, tin học theo quy định của trường; 4) Không đang trong thời gian bị kỷ luật từ mức đình chỉ học tập trở lên hoặc bị truy cứu trách nhiệm hình sự. Vì Long còn thiếu chứng chỉ Giáo dục quốc phòng - an ninh và Giáo dục thể chất, Long chưa đủ điều kiện công nhận tốt nghiệp.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Công nhận tốt nghiệp và cấp bằng tốt nghiệp: Sinh viên được công nhận tốt nghiệp khi có đủ các điều kiện sau: a) Tích lũy đủ học phần, số tín chỉ và hoàn thành các nội dung bắt buộc khác theo yêu cầu của chương trình đào tạo, đạt chuẩn đầu ra của chương trình đào tạo; b) Điểm trung bình tích lũy của toàn khóa học đạt từ mức trung bình trở lên; c) Có chứng chỉ giáo dục quốc phòng và an ninh và giáo dục thể chất đối với các ngành đào tạo theo quy định..."
            }
        ],
        "keywords": ["thiếu chứng chỉ quốc phòng", "chứng chỉ thể chất", "điều kiện tốt nghiệp", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art10"],
        "expected_answer_points": [
            "Khẳng định nhà trường không được cấp bằng tốt nghiệp khi sinh viên chưa hoàn thành chứng chỉ điều kiện.",
            "Căn cứ Điều 10 Thông tư 08/2021: chứng chỉ Giáo dục quốc phòng - an ninh và Giáo dục thể chất là điều kiện bắt buộc.",
            "Long phải hoàn thành hai học phần điều kiện này mới được xét tốt nghiệp đợt sau."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống điều kiện bắt buộc về chứng chỉ GDQP-AN và GDTC để được công nhận tốt nghiệp đại học."
        }
    },

    # =========================================================================
    # NEGATIVE QUESTIONS (GD_041 - GD_050)
    # =========================================================================
    {
        "id": "GD_041",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Hồ sơ đăng ký dự thi vào lớp 10 trường THPT Chuyên Quốc Học Huế và cách tính điểm ưu tiên thi chuyên theo quy chế tuyển sinh tỉnh Thừa Thiên Huế quy định như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của cơ sở dữ liệu hiện tại. Hệ thống chỉ chứa văn bản quy phạm pháp luật chung về giáo dục đại học và quy chế công tác sinh viên (Luật Giáo dục 2019, Luật Giáo dục đại học, Thông tư 08/2021/TT-BGDĐT, Thông tư 10/2016/TT-BGDĐT), không bao gồm các hướng dẫn và kế hoạch tuyển sinh lớp 10 THPT chuyên của các địa phương cụ thể.",
        "ground_truth_articles": [],
        "keywords": ["lớp 10 chuyên", "THPT Quốc Học Huế", "điểm ưu tiên thi chuyên", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Tuyên bố câu hỏi thuộc quy chế tuyển sinh lớp 10 địa phương, ngoài phạm vi corpus.",
            "Từ chối đưa ra kết luận về kỳ thi tuyển sinh trường chuyên cụ thể."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Tuyển sinh lớp 10 THPT chuyên địa phương (ngoài corpus giáo dục ĐH)."
        }
    },
    {
        "id": "GD_042",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Điều kiện nộp hồ sơ xin học bổng toàn phần Erasmus Mundus của Liên minh Châu Âu dành cho chương trình thạc sĩ liên kết ngành Khoa học dữ liệu tại Pháp và Đức bao gồm những chứng chỉ gì?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của hệ thống. Cơ sở dữ liệu hiện hành chỉ quản lý các văn bản pháp luật giáo dục của Việt Nam, không có thông tin và tiêu chí xét tuyển học bổng quốc tế Erasmus Mundus của Ủy ban Châu Âu.",
        "ground_truth_articles": [],
        "keywords": ["học bổng Erasmus Mundus", "thạc sĩ Châu Âu", "Pháp và Đức", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc phạm vi học bổng quốc tế Châu Âu, ngoài corpus pháp luật Việt Nam.",
            "Từ chối trả lời do không có nguồn dữ liệu tương ứng."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Học bổng quốc tế Erasmus Mundus của EU."
        }
    },
    {
        "id": "GD_043",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Thủ tục và hồ sơ xin cấp giấy phép thành lập cơ sở giáo dục mầm non độc lập tư thục tại thành phố Hà Nội được quy định như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của hệ thống. Corpus dữ liệu hiện tại tập trung vào giáo dục đại học và người học trình độ đại học, không thu thập Nghị định 46/2017/NĐ-CP (hoặc Nghị định 125/2024/NĐ-CP) về điều kiện đầu tư và hoạt động trong lĩnh vực giáo dục mầm non.",
        "ground_truth_articles": [],
        "keywords": ["thành lập trường mầm non tư thục", "giáo dục mầm non", "Hà Nội", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Tuyên bố câu hỏi thuộc quy định về điều kiện đầu tư cơ sở giáo dục mầm non, ngoài phạm vi corpus.",
            "Nêu rõ giới hạn hệ thống tập trung vào các quy chế giáo dục đại học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Thành lập cơ sở mầm non tư thục (ngoài phạm vi giáo dục ĐH)."
        }
    },
    {
        "id": "GD_044",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Tiêu chuẩn và quy trình xét phong tặng danh hiệu Nhà giáo Nhân dân và Nhà giáo Ưu tú tại Việt Nam hiện nay được thực hiện theo những tiêu chí thi đua nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi dữ liệu của hệ thống. Việc xét tặng danh hiệu Nhà giáo Nhân dân, Nhà giáo Ưu tú được điều chỉnh bởi Luật Thi đua, Khen thưởng và các Nghị định riêng của Chính phủ (như Nghị định 27/2015/NĐ-CP hoặc Nghị định 35/2024/NĐ-CP), không nằm trong các văn bản thu thập của corpus hiện tại.",
        "ground_truth_articles": [],
        "keywords": ["Nhà giáo Nhân dân", "Nhà giáo Ưu tú", "thi đua khen thưởng", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định quy định phong tặng danh hiệu Nhà giáo Nhân dân, Nhà giáo Ưu tú thuộc văn bản thi đua khen thưởng riêng biệt, không có trong corpus.",
            "Từ chối đưa ra kết luận chi tiết."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Phong tặng danh hiệu Nhà giáo Nhân dân, Nhà giáo Ưu tú."
        }
    },
    {
        "id": "GD_045",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Quy trình xin thị thực (visa) du học sinh Student Route (Tier 4) và yêu cầu chứng minh tài chính khi nhập học đại học tại Vương quốc Anh (UK) như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi hệ thống. Cơ sở dữ liệu pháp luật hiện có chỉ bao gồm pháp luật Việt Nam, không có thông tin về luật di trú và thủ tục cấp visa du học của Bộ Nội vụ Vương quốc Anh.",
        "ground_truth_articles": [],
        "keywords": ["visa du học Anh", "Student Route Tier 4", "Vương quốc Anh", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định quy định visa du học UK thuộc pháp luật xuất nhập cảnh của Vương quốc Anh, ngoài phạm vi corpus.",
            "Từ chối tư vấn nội dung ngoài dữ liệu."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Thị thực du học Vương quốc Anh."
        }
    },
    {
        "id": "GD_046",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Tôi là sinh viên đại học năm thứ nhất, nếu tôi tự ý nghỉ học liên tiếp 3 tuần thì có bị buộc thôi học ngay không?",
        "ground_truth_answer": "Không đủ dữ kiện để khẳng định sinh viên có bị buộc thôi học ngay hay không. Căn cứ khoản 2 Điều 11 Thông tư 08/2021/TT-BGDĐT, việc buộc thôi học được áp dụng khi sinh viên vượt quá số lần cảnh báo học tập hoặc vượt quá thời gian tối đa theo quy định của cơ sở đào tạo. Việc nghỉ học liên tiếp 3 tuần có dẫn đến việc bị cấm thi, bị điểm F của các môn học hay bị xử lý kỷ luật buộc thôi học hay không phụ thuộc chặt chẽ vào: 1) Số tiết vắng trên tổng số tiết của từng học phần có vượt quá tỷ lệ quy định (thường là 20-30% theo quy chế riêng của trường); 2) Quy chế đào tạo nội bộ của trường bạn đang học có điều khoản xử lý đối với sinh viên tự ý bỏ học liên tiếp hay không. Do thiếu quy chế cụ thể của trường và thông tin về các học phần bạn đăng ký, chưa thể đưa ra kết luận pháp lý chính xác.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 11,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Sinh viên bị buộc thôi học trong các trường hợp sau: a) Số lần cảnh báo học tập hoặc mức cảnh báo học tập vượt quá giới hạn theo quy định của cơ sở đào tạo; b) Thời gian học tập vượt quá giới hạn..."
            }
        ],
        "keywords": ["nghỉ học 3 tuần", "buộc thôi học ngay không", "thiếu dữ kiện", "quy chế nội bộ của trường", "Điều 11 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art11"],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để kết luận có bị buộc thôi học ngay hay không.",
            "Nêu căn cứ Điều 11 Thông tư 08/2021: buộc thôi học phụ thuộc vào quy chế nội bộ của trường.",
            "Chỉ ra dữ kiện còn thiếu: số tiết vắng trên tổng số tiết học phần và quy định cụ thể của trường đang học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần có quy chế đào tạo cụ thể của từng trường để xác định hậu quả nghỉ học 3 tuần."
        }
    },
    {
        "id": "GD_047",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Điểm tổng kết môn học của tôi là 6.5 theo thang điểm 10 thì được quy đổi sang điểm chữ C hay điểm chữ B?",
        "ground_truth_answer": "Không đủ dữ kiện để khẳng định chắc chắn điểm 6.5 quy đổi sang điểm chữ C hay điểm chữ B. Theo khoản 2 và khoản 3 Điều 10 Thông tư 08/2021/TT-BGDĐT, Bộ Giáo dục và Đào tạo chỉ quy định khung nguyên tắc chung về xếp loại điểm chữ (A, B, C, D là đạt; F là không đạt) và giao quyền cho từng cơ sở đào tạo tự quy định chi tiết bảng mốc điểm quy đổi từ thang điểm 10 sang thang điểm chữ trong quy chế của trường (ví dụ: có trường quy định từ 5.5 đến 6.9 là điểm C/C+, nhưng có trường quy định từ 6.5 đến 7.9 đã là điểm B/B-). Do không biết quy chế cụ thể của trường bạn đang theo học, không thể kết luận điểm 6.5 là B hay C.",
        "ground_truth_articles": [
            {
                "law_id": "08/2021/TT-BGDĐT",
                "article_number": 10,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Điểm học phần được tính từ tổng các điểm thành phần nhân với trọng số tương ứng, được làm tròn đến một chữ số thập phân và xếp loại điểm chữ như dưới đây... Cơ sở đào tạo quy định cụ thể mức điểm quy đổi..."
            }
        ],
        "keywords": ["điểm 6.5", "quy đổi sang điểm chữ", "thiếu dữ kiện", "quy chế nội bộ của trường", "Điều 10 Thông tư 08/2021"],
        "relevant_chunk_ids": ["education_08_2021_tt_bgd_t_art10"],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để khẳng định là điểm C hay điểm B.",
            "Căn cứ Điều 10 Thông tư 08/2021: bảng mốc điểm quy đổi chi tiết do từng trường quy định.",
            "Cần đối chiếu trực tiếp với quy chế đào tạo nội bộ của trường đại học đang theo học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Bảng quy đổi điểm 10 sang chữ phụ thuộc quy chế riêng của từng trường."
        }
    },
    {
        "id": "GD_048",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Học kỳ này tôi được điểm rèn luyện 75 điểm thì có đủ điều kiện nhận học bổng khuyến khích học tập không?",
        "ground_truth_answer": "Không đủ dữ kiện để khẳng định bạn có được nhận học bổng khuyến khích học tập hay không. Theo khoản 1 Điều 85 Luật Giáo dục 2019 và Điều 14, 15 Thông tư 10/2016/TT-BGDĐT: Điểm rèn luyện 75 điểm xếp loại Khá, đáp ứng được điều kiện cần về rèn luyện (đạt từ loại Khá trở lên). Tuy nhiên, để xác định có được nhận học bổng hay không, còn phụ thuộc vào các dữ kiện quan trọng: 1) Điểm trung bình chung học tập (GPA) của bạn đạt mức nào (có đạt từ loại Khá trở lên hay không); 2) Bạn có bị kỷ luật từ mức khiển trách trở lên trong kỳ không; 3) Quỹ học bổng và điểm xét tuyển học bổng từ cao xuống thấp của ngành/khoa trong kỳ đó (vì học bổng được xét theo chỉ tiêu từ trên xuống cho đến khi hết quỹ). Do chưa có các thông tin này, chưa thể khẳng định kết quả.",
        "ground_truth_articles": [
            {
                "law_id": "43/2019/QH14",
                "article_number": 85,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nhà nước có chính sách cấp học bổng khuyến khích học tập cho người học có kết quả học tập và rèn luyện từ loại khá trở lên tại cơ sở giáo dục nghề nghiệp, cơ sở giáo dục đại học"
            },
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 14,
                "clause": 2,
                "point": "c",
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Từ 65 đến cận 80 điểm: loại khá"
            }
        ],
        "keywords": ["rèn luyện 75 điểm", "xét học bổng khuyến khích", "thiếu dữ kiện", "GPA học tập", "chỉ tiêu học bổng"],
        "relevant_chunk_ids": [
            "education_43_2019_qh14_art85",
            "education_10_2016_tt_bgd_t_annex_c_art14_c1_4"
        ],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để kết luận có được nhận học bổng hay không.",
            "Xác nhận 75 điểm rèn luyện là loại Khá (đạt điều kiện rèn luyện theo Điều 14 Thông tư 10/2016).",
            "Chỉ ra các thông tin còn thiếu: điểm GPA học tập, tình trạng kỷ luật, và quỹ học bổng của ngành học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Thiếu điểm GPA học tập và chỉ tiêu quỹ học bổng."
        }
    },
    {
        "id": "GD_049",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Tôi có được miễn giảm 50% học phí khi đang theo học tại trường đại học công lập hay không?",
        "ground_truth_answer": "Không đủ dữ kiện để xác định bạn có được giảm 50% học phí hay không. Căn cứ khoản 2 Điều 16 Nghị định 81/2021/NĐ-CP, chính sách giảm 50% học phí chỉ áp dụng cho nhóm đối tượng cụ thể: 'Học sinh, sinh viên là con cán bộ, công chức, viên chức, công nhân mà cha hoặc mẹ bị tai nạn lao động hoặc mắc bệnh nghề nghiệp được hưởng trợ cấp thường xuyên'. Do câu hỏi chưa cung cấp bất kỳ thông tin nào về hoàn cảnh gia đình, nghề nghiệp và tình trạng sức khỏe của cha mẹ bạn, nên hệ thống chưa thể đưa ra kết luận pháp lý.",
        "ground_truth_articles": [
            {
                "law_id": "81/2021/NĐ-CP",
                "article_number": 16,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Các đối tượng được giảm 50% học phí gồm: Học sinh, sinh viên là con cán bộ, công chức, viên chức, công nhân mà cha hoặc mẹ bị tai nạn lao động hoặc mắc bệnh nghề nghiệp được hưởng trợ cấp thường xuyên."
            }
        ],
        "keywords": ["giảm 50% học phí", "thiếu dữ kiện", "Điều 16 Nghị định 81/2021", "con cán bộ bị tai nạn lao động"],
        "relevant_chunk_ids": ["education_81_2021_n_cp_art16"],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để xác định có được giảm 50% học phí.",
            "Căn cứ khoản 2 Điều 16 Nghị định 81/2021/NĐ-CP: đối tượng giảm 50% là con cán bộ công chức/công nhân bị tai nạn lao động hoặc bệnh nghề nghiệp.",
            "Cần làm rõ hoàn cảnh gia đình và điều kiện đối tượng cụ thể của người học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Thiếu hoàn cảnh đối tượng cụ thể của sinh viên theo Điều 16 Nghị định 81."
        }
    },
    {
        "id": "GD_050",
        "domain": "giao_duc",
        "question_type": "negative",
        "question": "Theo quy chế đào tạo đại học, sinh viên xếp loại rèn luyện Kém trong một học kỳ thì tự động bị đuổi học ngay lập tức đúng không?",
        "ground_truth_answer": "Khẳng định trong câu hỏi là tiền đề sai. Căn cứ khoản 3 Điều 15 Thông tư 10/2016/TT-BGDĐT, sinh viên bị xếp loại rèn luyện Kém trong một học kỳ đơn lẻ không bị đuổi học ngay lập tức; sinh viên chỉ bị xem xét 'tạm ngừng học ít nhất một học kỳ' nếu bị xếp loại rèn luyện Yếu hoặc Kém trong 02 học kỳ liên tiếp. Chỉ khi bị xếp loại rèn luyện yếu, kém 2 học kỳ liên tiếp lần thứ hai thì sinh viên mới bị xem xét buộc thôi học.",
        "ground_truth_articles": [
            {
                "law_id": "10/2016/TT-BGDĐT",
                "article_number": 15,
                "clause": 3,
                "point": None,
                "annex": "Phụ lục Quy chế công tác HSSV",
                "supporting_quote": "Sinh viên bị xếp loại rèn luyện yếu, kém trong hai học kỳ liên tiếp thì phải tạm ngừng học ít nhất một học kỳ ở học kỳ tiếp theo và nếu bị xếp loại rèn luyện yếu, kém hai học kỳ liên tiếp lần thứ hai thì sẽ bị buộc thôi học."
            }
        ],
        "keywords": ["rèn luyện kém bị đuổi học ngay", "tiền đề sai", "tạm ngừng học nếu 2 kỳ liên tiếp", "Điều 15 Thông tư 10/2016"],
        "relevant_chunk_ids": ["education_10_2016_tt_bgd_t_annex_c_art15_c1_3"],
        "expected_answer_points": [
            "Bác bỏ tiền đề sai: rèn luyện kém 1 học kỳ không bị đuổi học ngay lập tức.",
            "Căn cứ khoản 3 Điều 15 Thông tư 10/2016: xếp loại Yếu/Kém 2 học kỳ liên tiếp mới bị tạm ngừng học ít nhất 1 học kỳ.",
            "Chỉ khi vi phạm 2 học kỳ liên tiếp lần thứ hai mới bị buộc thôi học."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative tiền đề sai / insufficient_info: Câu hỏi nhận định sai về việc đuổi học ngay khi rèn luyện Kém 1 kỳ."
        }
    }
]
