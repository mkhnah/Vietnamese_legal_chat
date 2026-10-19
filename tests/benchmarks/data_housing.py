"""
Housing domain benchmark questions (50 questions: TT_001 to TT_050).
Distribution:
- 20 Direct (TT_001 to TT_020)
- 20 Scenario (TT_021 to TT_040)
- 10 Negative (TT_041 to TT_050): 5 out_of_scope, 5 insufficient_info
All ground-truth citations and chunk IDs are verified against legal_chunks.jsonl and law_metadata.json.
"""

HOUSING_QUESTIONS = [
    # =========================================================================
    # DIRECT QUESTIONS (TT_001 - TT_020)
    # =========================================================================
    {
        "id": "TT_001",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Chủ nhà trọ có được tự ý áp mức giá điện 4.000 đồng/kWh cho sinh viên thuê trọ không và mức giá điện bán lẻ cho người thuê trọ được quy định như thế nào?",
        "ground_truth_answer": "Chủ nhà trọ hoàn toàn không được tự ý áp mức giá điện 4.000 đồng/kWh cho người thuê trọ. Theo khoản 4 Điều 1 Thông tư 25/2018/TT-BCT (sửa đổi Điều 10 Thông tư 16/2014/TT-BCT), chủ nhà trọ có trách nhiệm thu tiền điện của người thuê nhà theo đúng giá bán lẻ điện sinh hoạt do cơ quan nhà nước có thẩm quyền quy định; nghiêm cấm hành vi thu tiền điện cao hơn giá quy định. Cụ thể: 1) Nếu người thuê trọ có hợp đồng thuê từ 12 tháng trở lên và có đăng ký tạm trú: được cấp định mức theo biểu giá điện bậc thang (cứ 4 người tính là một hộ sử dụng điện); 2) Nếu thời hạn thuê dưới 12 tháng hoặc không kê khai đủ số người: áp dụng giá bán lẻ điện sinh hoạt bậc 3 (từ 101 - 200 kWh) cho toàn bộ sản lượng điện đo đếm được tại công tơ. Theo Quyết định 2699/QĐ-BCT (áp dụng từ 11/10/2024), mức giá bán lẻ điện bậc 3 là 2.271 đồng/kWh (chưa bao gồm thuế GTGT).",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp người thuê nhà không ký hợp đồng trực tiếp với bên bán điện thì chủ nhà trọ có trách nhiệm thu tiền điện của người thuê nhà theo đúng giá bán lẻ điện trong hoá đơn tiền điện hàng tháng... Trường hợp không thể kê khai được số người thì áp dụng giá bán lẻ điện sinh hoạt của bậc 3: từ 101 - 200 kWh cho toàn bộ sản lượng điện đo đếm được tại công tơ."
            },
            {
                "law_id": "2699/QĐ-BCT",
                "article_number": 1,
                "clause": None,
                "point": None,
                "annex": "Biểu giá bán lẻ điện",
                "supporting_quote": "Bậc 3: Cho kWh từ 101 - 200: 2.271 đồng/kWh."
            }
        ],
        "keywords": ["giá điện phòng trọ", "4.000 đồng/kWh", "giá điện bậc 3", "2.271 đồng/kWh", "Thông tư 25/2018", "Quyết định 2699/QĐ-BCT"],
        "relevant_chunk_ids": [
            "housing_25_2018_tt_bct_art1_c3_4",
            "housing_2699_q_bct_art1"
        ],
        "expected_answer_points": [
            "Khẳng định chủ nhà tự ý thu 4.000 đồng/kWh là vi phạm pháp luật.",
            "Căn cứ khoản 4 Điều 1 Thông tư 25/2018/TT-BCT: chủ nhà phải thu theo giá hóa đơn hoặc giá bậc 3 nếu không kê khai đủ số người.",
            "Căn cứ Quyết định 2699/QĐ-BCT: giá điện sinh hoạt bậc 3 hiện hành là 2.271 đồng/kWh (chưa VAT)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Hỏi trực tiếp về quy định giá điện phòng trọ sinh viên theo Thông tư 25/2018/TT-BCT và Quyết định 2699/QĐ-BCT."
        }
    },
    {
        "id": "TT_002",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Hợp đồng thuê nhà ở giữa cá nhân với cá nhân có bắt buộc phải công chứng hoặc chứng thực không và thời điểm có hiệu lực của hợp đồng là khi nào?",
        "ground_truth_answer": "Theo khoản 2 Điều 164 Luật Nhà ở 2023, hợp đồng thuê nhà ở giữa các cá nhân không bắt buộc phải công chứng, chứng thực, trừ trường hợp các bên có nhu cầu. Hợp đồng chỉ bắt buộc phải được lập thành văn bản (Điều 163). Về thời điểm có hiệu lực: Theo khoản 3 Điều 164 Luật Nhà ở 2023, trường hợp hợp đồng không bắt buộc phải công chứng, chứng thực thì thời điểm có hiệu lực của hợp đồng là do các bên thỏa thuận; trường hợp các bên không có thỏa thuận thì thời điểm có hiệu lực là thời điểm ký kết hợp đồng.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 163,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng về nhà ở do các bên thỏa thuận và phải được lập thành văn bản bao gồm các nội dung sau đây..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 164,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp cho thuê, cho mượn, cho ở nhờ, ủy quyền quản lý nhà ở thì không bắt buộc phải công chứng, chứng thực hợp đồng, trừ trường hợp các bên có nhu cầu."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 164,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời điểm có hiệu lực của hợp đồng về nhà ở được quy định như sau: ... Trường hợp hợp đồng không thuộc diện quy định tại điểm a khoản này thì thời điểm có hiệu lực của hợp đồng do các bên thỏa thuận; trường hợp các bên không có thỏa thuận thì thời điểm có hiệu lực của hợp đồng là thời điểm ký kết hợp đồng."
            }
        ],
        "keywords": ["công chứng hợp đồng thuê nhà", "không bắt buộc công chứng", "thời điểm có hiệu lực", "Điều 163", "Điều 164 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art163",
            "housing_27_2023_qh15_art164"
        ],
        "expected_answer_points": [
            "Hợp đồng thuê nhà ở không bắt buộc phải công chứng, chứng thực theo khoản 2 Điều 164 Luật Nhà ở 2023.",
            "Hợp đồng bắt buộc phải lập thành văn bản theo Điều 163.",
            "Hiệu lực hợp đồng do hai bên thỏa thuận, nếu không thỏa thuận thì có hiệu lực kể từ thời điểm ký kết theo khoản 3 Điều 164."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu quy định công chứng và hiệu lực hợp đồng thuê nhà theo Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_003",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Quy định về mục đích đặt cọc và phương thức xử lý tiền đặt cọc khi giao kết hoặc thực hiện hợp đồng thuê nhà theo Bộ luật Dân sự 2015 như thế nào?",
        "ground_truth_answer": "Theo Điều 328 Bộ luật Dân sự 2015: Đặt cọc là việc một bên giao cho bên kia một khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị khác trong một thời hạn để bảo đảm giao kết hoặc thực hiện hợp đồng. Xử lý tài sản đặt cọc: 1) Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; 2) Nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc; 3) Nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc (trừ trường hợp có thỏa thuận khác).",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Đặt cọc: 1. Đặt cọc là việc một bên giao cho bên kia một khoản tiền hoặc kim khí quý... để bảo đảm giao kết hoặc thực hiện hợp đồng. 2. Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối... tài sản đặt cọc thuộc về bên nhận đặt cọc; nếu bên nhận đặt cọc từ chối... phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thỏa thuận khác."
            }
        ],
        "keywords": ["đặt cọc thuê nhà", "Điều 328 Bộ luật Dân sự", "xử lý tiền cọc", "phạt cọc", "hoàn trả cọc"],
        "relevant_chunk_ids": ["housing_91_2015_qh13_art328"],
        "expected_answer_points": [
            "Mục đích đặt cọc: bảo đảm giao kết hoặc thực hiện hợp đồng theo khoản 1 Điều 328.",
            "Khi hợp đồng hoàn thành: tiền cọc được trả lại hoặc trừ vào tiền thuê.",
            "Quy tắc phạt cọc: bên đặt cọc vi phạm thì mất cọc; bên nhận cọc vi phạm thì trả lại cọc và đền thêm một khoản tương đương (trừ khi thỏa thuận khác)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp định nghĩa và nguyên tắc xử lý đặt cọc theo Điều 328 BLDS 2015."
        }
    },
    {
        "id": "TT_004",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Bên cho thuê nhà ở có những quyền cơ bản nào theo quy định của Luật Nhà ở 2023?",
        "ground_truth_answer": "Theo quy định tại Luật Nhà ở 2023 (Điều 170, Điều 172) và Bộ luật Dân sự 2015 (Điều 473, 480, 481): Bên cho thuê nhà ở có các quyền: 1) Yêu cầu bên thuê trả đủ tiền thuê nhà đúng thời hạn và phương thức đã thỏa thuận trong hợp đồng; 2) Yêu cầu bên thuê sử dụng nhà ở đúng mục đích, công năng và giữ gìn tài sản gắn liền với nhà ở; 3) Yêu cầu bên thuê sửa chữa hư hỏng hoặc bồi thường thiệt hại do lỗi của bên thuê gây ra; 4) Được điều chỉnh giá thuê nhà ở theo thỏa thuận trong hợp đồng (nếu có); 5) Đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên thuê có một trong các hành vi vi phạm nghiêm trọng theo Điều 172; 6) Nhận lại nhà ở khi hết hạn hợp đồng thuê.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 170,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời hạn thuê, giá thuê, cho thuê lại nhà ở: ... Giá thuê nhà ở do các bên thỏa thuận..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên thuê có một trong các hành vi sau đây..."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 481,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả đủ tiền thuê theo đúng thời hạn đã thỏa thuận"
            }
        ],
        "keywords": ["quyền của bên cho thuê", "Điều 170", "Điều 172 Luật Nhà ở 2023", "Điều 481 BLDS", "nhận lại nhà thuê"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art170",
            "housing_27_2023_qh15_art172",
            "housing_91_2015_qh13_art481"
        ],
        "expected_answer_points": [
            "Quyền nhận đủ tiền thuê nhà đúng hạn theo hợp đồng.",
            "Quyền yêu cầu bên thuê sử dụng nhà đúng mục đích, bồi thường hư hỏng.",
            "Quyền đơn phương chấm dứt hợp đồng khi bên thuê vi phạm theo Điều 172 Luật Nhà ở 2023.",
            "Quyền nhận lại nhà ở khi chấm dứt thời hạn thuê."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các quyền cơ bản của bên cho thuê nhà ở theo Luật Nhà ở và BLDS."
        }
    },
    {
        "id": "TT_005",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Bên cho thuê nhà ở có những nghĩa vụ cơ bản nào đối với bên thuê theo quy định pháp luật hiện hành?",
        "ground_truth_answer": "Theo Điều 476, 477, 478 Bộ luật Dân sự 2015 và Luật Nhà ở 2023: Bên cho thuê nhà ở có các nghĩa vụ: 1) Giao nhà ở cho bên thuê đúng tình trạng, đúng thời hạn và địa điểm đã thỏa thuận; 2) Bảo đảm quyền sử dụng tài sản ổn định cho bên thuê, không can thiệp trái pháp luật hoặc xâm phạm chỗ ở riêng tư của bên thuê (Điều 478); 3) Bảo đảm giá trị sử dụng của nhà thuê: phải sửa chữa các hư hỏng, khuyết tật lớn của nhà ở (như dột mái, nứt tường, hỏng hệ thống điện nước ngầm), trừ những hư hỏng nhỏ do bên thuê làm phát sinh hoặc hao mòn tự nhiên (Điều 477); 4) Thông báo cho bên thuê biết về quyền của người thứ ba đối với nhà thuê (nếu có chấp nợ, thế chấp); 5) Thu tiền điện, nước đúng biểu giá quy định của Nhà nước đối với người thuê trọ.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 476,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải giao tài sản cho bên thuê đúng số lượng, chất lượng, chủng loại, tình trạng... và đúng thời điểm, địa điểm đã thỏa thuận"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng như đã thỏa thuận, phù hợp với mục đích thuê trong suốt thời gian thuê; phải sửa chữa những hư hỏng, khuyết tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên thuê phải tự sửa chữa."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định cho bên thuê."
            }
        ],
        "keywords": ["nghĩa vụ của bên cho thuê", "bảo đảm giá trị sử dụng", "sửa chữa hư hỏng", "Điều 476", "Điều 477", "Điều 478 BLDS"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art476",
            "housing_91_2015_qh13_art477",
            "housing_91_2015_qh13_art478"
        ],
        "expected_answer_points": [
            "Bàn giao nhà đúng thời hạn, tình trạng như đã thỏa thuận.",
            "Bảo đảm quyền sử dụng tài sản ổn định cho bên thuê.",
            "Nghĩa vụ sửa chữa các hư hỏng lớn, bảo đảm an toàn của nhà thuê theo Điều 477 BLDS 2015."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các nghĩa vụ của bên cho thuê tài sản/nhà ở theo BLDS 2015."
        }
    },
    {
        "id": "TT_006",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Người đi thuê nhà trọ được pháp luật bảo đảm những quyền lợi cơ bản nào theo quy định của Luật Nhà ở 2023 và Bộ luật Dân sự 2015?",
        "ground_truth_answer": "Theo Luật Nhà ở 2023 (Điều 170, 172, 173) và Bộ luật Dân sự 2015 (Điều 477, 478): Bên thuê nhà ở có các quyền: 1) Nhận bàn giao nhà ở đúng thời hạn và tình trạng thỏa thuận; 2) Được sử dụng nhà ở ổn định trong suốt thời hạn thuê; 3) Yêu cầu bên cho thuê sửa chữa kịp thời các hư hỏng lớn của nhà ở; trường hợp bên cho thuê không sửa chữa sau khi đã thông báo thì bên thuê có quyền tự sửa chữa và yêu cầu thanh toán hoặc trừ vào tiền thuê (khoản 2 Điều 477 BLDS); 4) Quyền tiếp tục thuê nhà ở khi có sự thay đổi chủ sở hữu nhà ở (Điều 173 Luật Nhà ở 2023); 5) Quyền đơn phương chấm dứt hợp đồng khi bên cho thuê vi phạm nghiêm trọng thỏa thuận hoặc tự ý tăng giá thuê bất hợp lý (khoản 2 Điều 172 Luật Nhà ở 2023); 6) Quyền được nhận lại tiền đặt cọc khi chấm dứt hợp đồng đúng quy định.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên cho thuê nhà ở có một trong các hành vi sau đây: a) Không sửa chữa nhà ở khi có hư hỏng nặng; b) Tăng giá thuê nhà ở bất hợp lý..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 173,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Quyền tiếp tục thuê nhà ở: Trường hợp chủ sở hữu nhà ở chết mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được tiếp tục thuê... Trường hợp chủ sở hữu chuyển quyền sở hữu nhà ở đang cho thuê... bên thuê được tiếp tục thuê đến hết hạn hợp đồng."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp tài sản thuê bị giảm sút giá trị sử dụng mà không do lỗi của bên thuê thì bên thuê có quyền yêu cầu bên cho thuê thực hiện một hoặc một số biện pháp sau đây: a) Sửa chữa tài sản; b) Giảm giá thuê; c) Đổi tài sản khác hoặc đơn phương chấm dứt thực hiện hợp đồng..."
            }
        ],
        "keywords": ["quyền của người thuê nhà", "tiếp tục thuê khi đổi chủ", "tự sửa chữa trừ tiền thuê", "Điều 172", "Điều 173 Luật Nhà ở 2023", "Điều 477 BLDS"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art172",
            "housing_27_2023_qh15_art173",
            "housing_91_2015_qh13_art477"
        ],
        "expected_answer_points": [
            "Được sử dụng nhà ổn định và yêu cầu sửa chữa hư hỏng.",
            "Quyền tự sửa chữa và trừ tiền thuê nếu chủ nhà không chịu sửa sau khi thông báo.",
            "Quyền tiếp tục thuê nhà khi chủ nhà bán hoặc chuyển nhượng nhà theo Điều 173.",
            "Quyền đơn phương chấm dứt hợp đồng khi chủ nhà vi phạm theo Điều 172."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các quyền cơ bản của người thuê nhà theo Luật Nhà ở và BLDS."
        }
    },
    {
        "id": "TT_007",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Khi thuê nhà ở, bên thuê phải tuân thủ những nghĩa vụ và trách nhiệm pháp lý nào đối với tài sản thuê và bên cho thuê?",
        "ground_truth_answer": "Theo Điều 479, 480, 481, 482 Bộ luật Dân sự 2015 và Luật Nhà ở 2023: Bên thuê nhà ở có các nghĩa vụ: 1) Sử dụng nhà ở đúng mục đích đã thỏa thuận trong hợp đồng (Điều 480); không được tự ý chuyển đổi mục đích sử dụng (như làm kho hóa chất, xưởng gia công gây ồn); 2) Trả đủ tiền thuê nhà và tiền dịch vụ (điện, nước, vệ sinh) theo đúng kỳ hạn đã thỏa thuận (Điều 481); 3) Giữ gìn, bảo quản tài sản thuê, tự sửa chữa các hư hỏng nhỏ theo tập quán (Điều 479); nếu làm mất mát, hư hỏng tài sản do lỗi của mình thì phải bồi thường; 4) Không được tự ý sửa chữa, cải tạo, cơi nới hoặc đập phá nhà ở nếu không có sự đồng ý bằng văn bản của bên cho thuê; 5) Không được cho người khác thuê lại nếu không được bên cho thuê đồng ý (Điều 475); 6) Trả lại nhà ở đúng tình trạng đã nhận (trừ hao mòn tự nhiên) khi hết hạn hợp đồng thuê (Điều 482).",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 479,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 480,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải sử dụng tài sản thuê theo đúng công dụng của tài sản và đúng mục đích đã thỏa thuận."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 481,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả đủ tiền thuê theo đúng thời hạn đã thỏa thuận"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 482,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả lại tài sản thuê trong tình trạng như khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình trạng đã thỏa thuận"
            }
        ],
        "keywords": ["nghĩa vụ của bên thuê", "sử dụng đúng mục đích", "trả tiền thuê đúng hạn", "trả lại tài sản", "Điều 479", "Điều 480", "Điều 481", "Điều 482 BLDS"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art479",
            "housing_91_2015_qh13_art480",
            "housing_91_2015_qh13_art481",
            "housing_91_2015_qh13_art482"
        ],
        "expected_answer_points": [
            "Sử dụng nhà đúng mục đích đã thỏa thuận theo Điều 480 BLDS.",
            "Trả tiền thuê đầy đủ, đúng hạn theo Điều 481 BLDS.",
            "Bảo quản tài sản, bồi thường nếu làm hỏng do lỗi và trả lại tài sản đúng hạn (trừ hao mòn tự nhiên) theo Điều 479, 482 BLDS."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các nghĩa vụ của bên thuê nhà theo Bộ luật Dân sự 2015."
        }
    },
    {
        "id": "TT_008",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Chủ nhà (bên cho thuê) được quyền đơn phương chấm dứt hợp đồng thuê nhà ở trước thời hạn khi bên thuê có những hành vi vi phạm nào theo Luật Nhà ở 2023?",
        "ground_truth_answer": "Theo khoản 1 Điều 172 Luật Nhà ở 2023, bên cho thuê nhà ở có quyền đơn phương chấm dứt hợp đồng thuê nhà khi bên thuê có một trong các hành vi: a) Không trả tiền thuê nhà ở theo thỏa thuận từ 03 tháng trở lên mà không có lý do chính đáng; b) Sử dụng nhà ở không đúng mục đích đã thỏa thuận trong hợp đồng; c) Tự ý đục phá, cơi nới, cải tạo, phá dỡ nhà ở đang thuê; d) Cho thuê lại, cho mượn, cho ở nhờ nhà ở đang thuê mà không có sự đồng ý của bên cho thuê; đ) Làm mất trật tự, vệ sinh môi trường, ảnh hưởng nghiêm trọng đến sinh hoạt của những người xung quanh đã được lập biên bản đến lần thứ ba mà không khắc phục; e) Thuộc trường hợp nhà ở thuộc sở hữu nhà nước bị thu hồi.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên thuê có một trong các hành vi sau đây: a) Không trả tiền thuê nhà ở theo thỏa thuận từ 03 tháng trở lên mà không có lý do chính đáng; b) Sử dụng nhà ở không đúng mục đích thỏa thuận... c) Tự ý đục phá, cơi nới, cải tạo, phá dỡ... d) Cho mượn, cho ở nhờ, cho thuê lại nhà ở đang thuê mà không có sự đồng ý của bên cho thuê; đ) Làm mất trật tự, vệ sinh môi trường... đã được lập biên bản đến lần thứ ba..."
            }
        ],
        "keywords": ["chủ nhà đơn phương chấm dứt", "chậm trả tiền 3 tháng", "sử dụng sai mục đích", "tự ý cải tạo", "cho thuê lại trái phép", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art172"],
        "expected_answer_points": [
            "Bên thuê chậm trả tiền thuê từ 03 tháng trở lên không có lý do chính đáng.",
            "Sử dụng nhà sai mục đích hoặc tự ý đục phá, cơi nới, cải tạo nhà thuê.",
            "Tự ý cho thuê lại, cho mượn nhà mà không có sự đồng ý của chủ nhà.",
            "Làm mất trật tự, vệ sinh đã lập biên bản lần 3 mà không khắc phục."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các trường hợp bên cho thuê được đơn phương chấm dứt HĐ thuê nhà theo Điều 172 Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_009",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Người đi thuê phòng trọ hoặc nhà ở được phép đơn phương hủy bỏ, chấm dứt hợp đồng thuê trong những trường hợp nào do lỗi của bên cho thuê?",
        "ground_truth_answer": "Theo khoản 2 Điều 172 Luật Nhà ở 2023, bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên cho thuê nhà ở có một trong các hành vi: a) Không sửa chữa nhà ở khi có hư hỏng nặng mà đe dọa an toàn sử dụng của người thuê; b) Tăng giá thuê nhà ở bất hợp lý hoặc tăng giá thuê mà không thông báo trước cho bên thuê theo thỏa thuận trong hợp đồng; c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người thứ ba (như nhà bị tranh chấp, kê biên, cản trở sử dụng).",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên cho thuê nhà ở có một trong các hành vi sau đây: a) Không sửa chữa nhà ở khi có hư hỏng nặng; b) Tăng giá thuê nhà ở bất hợp lý hoặc tăng giá thuê mà không thông báo trước cho bên thuê theo thỏa thuận; c) Khi quyền sử dụng nhà ở bị hạn chế do lợi ích của người thứ ba."
            }
        ],
        "keywords": ["người thuê đơn phương chấm dứt", "chủ nhà không sửa nhà hư hỏng nặng", "tự ý tăng giá nhà bất hợp lý", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art172"],
        "expected_answer_points": [
            "Bên cho thuê không chịu sửa chữa nhà ở khi bị hư hỏng nặng.",
            "Bên cho thuê tăng giá thuê nhà bất hợp lý hoặc tăng giá không thông báo trước theo thỏa thuận.",
            "Quyền sử dụng nhà ở bị hạn chế do lợi ích của người thứ ba (kê biên, thế chấp tranh chấp)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các trường hợp bên thuê được đơn phương chấm dứt hợp đồng theo khoản 2 Điều 172 Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_010",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Thời hạn thông báo trước bắt buộc khi một bên đơn phương chấm dứt hợp đồng thuê nhà ở là bao nhiêu ngày theo Luật Nhà ở 2023?",
        "ground_truth_answer": "Theo khoản 3 Điều 172 Luật Nhà ở 2023: Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày, trừ trường hợp các bên có thỏa thuận khác; trường hợp vi phạm quy định về thời hạn thông báo mà gây thiệt hại thì phải bồi thường theo quy định của pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày, trừ trường hợp các bên có thỏa thuận khác; trường hợp vi phạm quy định tại khoản này mà gây thiệt hại thì phải bồi thường theo quy định của pháp luật."
            }
        ],
        "keywords": ["thời hạn báo trước đơn phương chấm dứt", "ít nhất 30 ngày", "khoản 3 Điều 172 Luật Nhà ở 2023", "bồi thường thiệt hại"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art172"],
        "expected_answer_points": [
            "Thời hạn báo trước bắt buộc là ít nhất 30 ngày (trừ trường hợp hai bên có thỏa thuận khác).",
            "Hình thức thông báo: bằng văn bản hoặc hình thức khác do hai bên thỏa thuận.",
            "Nếu vi phạm thời hạn báo trước mà gây thiệt hại thì bên vi phạm phải bồi thường thiệt hại."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu thời hạn báo trước tối thiểu 30 ngày khi đơn phương chấm dứt HĐ thuê nhà theo Điều 172."
        }
    },
    {
        "id": "TT_011",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Hợp đồng thuê nhà ở đương nhiên chấm dứt trong những trường hợp cụ thể nào theo quy định tại Luật Nhà ở 2023?",
        "ground_truth_answer": "Theo Điều 171 Luật Nhà ở 2023, hợp đồng thuê nhà ở chấm dứt trong các trường hợp sau đây: 1) Hợp đồng thuê nhà ở hết thời hạn; trường hợp hợp đồng không xác định thời hạn thì chấm dứt sau thời hạn thông báo theo thỏa thuận hoặc luật định; 2) Hai bên thỏa thuận chấm dứt hợp đồng; 3) Nhà ở cho thuê không còn hoặc bị sập đổ, hư hỏng nặng, nguy cơ sập đổ; 4) Một bên đơn phương chấm dứt hợp đồng đúng quy định tại Điều 172; 5) Nhà ở cho thuê thuộc diện bị Nhà nước thu hồi đất, giải tỏa hoặc trưng mua; 6) Nhà ở thuộc sở hữu nhà nước bị thu hồi theo quy định; 7) Bên thuê nhà ở là cá nhân chết mà không có ai cùng chung sống hoặc người thừa kế không có nhu cầu tiếp tục thuê.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 171,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Các trường hợp chấm dứt hợp đồng thuê nhà ở: 1. Hợp đồng thuê nhà ở hết thời hạn... 2. Hai bên thỏa thuận chấm dứt hợp đồng; 3. Nhà ở cho thuê không còn; 4. Bên thuê nhà ở chết hoặc có tuyên bố mất tích của Tòa án mà khi chết, mất tích không có ai cùng chung sống; 5. Nhà ở cho thuê bị hư hỏng nặng, có nguy cơ sập đổ hoặc thuộc khu vực đã có quyết định thu hồi đất..."
            }
        ],
        "keywords": ["chấm dứt hợp đồng thuê nhà", "hết thời hạn thuê", "nhà bị hư hỏng sập đổ", "Điều 171 Luật Nhà ở 2023", "thỏa thuận chấm dứt"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art171"],
        "expected_answer_points": [
            "Hết thời hạn thuê ghi trong hợp đồng.",
            "Hai bên thỏa thuận chấm dứt trước hạn.",
            "Nhà ở không còn hoặc bị hư hỏng nặng, có nguy cơ sập đổ, bị thu hồi đất.",
            "Bên thuê chết mà không có người cùng chung sống hoặc một bên đơn phương chấm dứt hợp pháp."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các trường hợp chấm dứt hợp đồng thuê nhà theo Điều 171 Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_012",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Quy định pháp luật về giá thuê nhà ở và điều kiện để điều chỉnh giá thuê nhà trong thời hạn hợp đồng như thế nào?",
        "ground_truth_answer": "Theo Điều 473 Bộ luật Dân sự 2015 và Điều 170 Luật Nhà ở 2023: Giá thuê nhà ở do các bên tự do thỏa thuận trong hợp đồng. Trong trường hợp hợp đồng thuê có thời hạn và không có thỏa thuận về việc điều chỉnh giá thuê thì bên cho thuê không được quyền tự ý điều chỉnh giá thuê trong suốt thời hạn hợp đồng. Bên cho thuê chỉ được quyền điều chỉnh giá thuê khi có thỏa thuận rõ ràng trong hợp đồng về thời điểm và điều kiện điều chỉnh giá (ví dụ thỏa thuận sau 1 năm được tăng giá tối đa 10%), hoặc khi hai bên đạt được sự đồng thuận sửa đổi phụ lục hợp đồng bằng văn bản.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 473,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê tài sản do các bên thỏa thuận hoặc do người thứ ba xác định theo yêu cầu của các bên, trừ trường hợp luật có quy định khác."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 170,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê nhà ở do các bên thỏa thuận; trường hợp Nhà nước có quy định về giá thuê nhà ở thì các bên phải tuân thủ quy định đó."
            }
        ],
        "keywords": ["giá thuê nhà ở", "thỏa thuận giá thuê", "điều chỉnh giá thuê", "Điều 473 BLDS 2015", "Điều 170 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art473",
            "housing_27_2023_qh15_art170"
        ],
        "expected_answer_points": [
            "Giá thuê do các bên tự do thỏa thuận theo Điều 473 BLDS và Điều 170 Luật Nhà ở 2023.",
            "Không được tự ý đơn phương tăng giá thuê trong thời hạn hợp đồng nếu hợp đồng không có thỏa thuận điều chỉnh giá.",
            "Mọi thay đổi giá thuê phải có sự đồng thuận của hai bên hoặc tuân theo điều khoản điều chỉnh đã ký."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu nguyên tắc tự do thỏa thuận giá thuê và điều kiện điều chỉnh giá thuê."
        }
    },
    {
        "id": "TT_013",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Trách nhiệm sửa chữa nhà ở khi xảy ra hư hỏng, xuống cấp trong thời gian thuê được phân định giữa bên cho thuê và bên thuê như thế nào?",
        "ground_truth_answer": "Theo Điều 477 và Điều 479 Bộ luật Dân sự 2015: Trách nhiệm sửa chữa được phân định như sau: 1) Trách nhiệm của bên cho thuê: Phải sửa chữa những hư hỏng, khuyết tật lớn của tài sản thuê để bảo đảm giá trị sử dụng và an toàn (như dột mái ngói, nứt vỡ kết cấu tường bê tông, hỏng đường ống nước ngầm, chập hệ thống điện chính), trừ những hư hỏng nhỏ; nếu bên cho thuê không sửa chữa sau khi đã được thông báo thì bên thuê có quyền tự sửa chữa và yêu cầu bên cho thuê thanh toán hoặc trừ vào tiền thuê (Điều 477); 2) Trách nhiệm của bên thuê: Phải bảo quản tài sản và thực hiện sửa chữa nhỏ theo tập quán (như thay bóng đèn cháy, thay vòi nước bị rò rỉ nhẹ do quá trình sử dụng thường ngày); nếu bên thuê gây mất mát hoặc hư hỏng tài sản do lỗi của mình thì phải bồi thường thiệt hại (Điều 479).",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng như đã thỏa thuận... phải sửa chữa những hư hỏng, khuyết tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên thuê phải tự sửa chữa."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 479,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường."
            }
        ],
        "keywords": ["trách nhiệm sửa chữa nhà", "hư hỏng lớn chủ nhà sửa", "sửa chữa nhỏ người thuê", "Điều 477", "Điều 479 BLDS 2015"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art477",
            "housing_91_2015_qh13_art479"
        ],
        "expected_answer_points": [
            "Chủ nhà (bên cho thuê) có nghĩa vụ sửa chữa hư hỏng lớn, khuyết tật tài sản theo Điều 477 BLDS 2015.",
            "Người thuê có nghĩa vụ bảo dưỡng, sửa chữa nhỏ theo tập quán theo Điều 479 BLDS 2015.",
            "Nếu chủ nhà không sửa chữa sau khi báo, người thuê được tự sửa và trừ vào tiền thuê nhà."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu phân định trách nhiệm sửa chữa hư hỏng tài sản thuê theo Điều 477 và 479 BLDS 2015."
        }
    },
    {
        "id": "TT_014",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Người thuê nhà ở có được quyền cho người khác thuê lại căn nhà hoặc phòng trọ mình đang thuê không?",
        "ground_truth_answer": "Theo Điều 475 Bộ luật Dân sự 2015 và điểm d khoản 1 Điều 172 Luật Nhà ở 2023: Người thuê nhà ở chỉ có quyền cho người khác thuê lại căn nhà hoặc phòng trọ nếu được bên cho thuê đồng ý (bằng văn bản hoặc thỏa thuận trong hợp đồng). Nếu bên thuê tự ý cho thuê lại mà không có sự đồng ý của bên cho thuê, bên cho thuê có quyền đơn phương chấm dứt hợp đồng thuê nhà theo điểm d khoản 1 Điều 172 Luật Nhà ở 2023, đồng thời yêu cầu bồi thường thiệt hại nếu có phát sinh.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 475,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê có quyền cho thuê lại tài sản mà mình đã thuê, nếu được bên cho thuê đồng ý."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "d",
                "annex": None,
                "supporting_quote": "Cho mượn, cho ở nhờ, cho thuê lại nhà ở đang thuê mà không có sự đồng ý của bên cho thuê"
            }
        ],
        "keywords": ["cho thuê lại nhà ở", "phải được chủ nhà đồng ý", "Điều 475 BLDS 2015", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art475",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Bên thuê chỉ được cho thuê lại khi có sự đồng ý của bên cho thuê theo Điều 475 BLDS 2015.",
            "Tự ý cho thuê lại là căn cứ để chủ nhà đơn phương chấm dứt hợp đồng theo điểm d khoản 1 Điều 172 Luật Nhà ở 2023."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu điều kiện cho thuê lại tài sản/nhà ở theo BLDS 2015 và Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_015",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Quyền của bên thuê nhà ở khi chủ sở hữu chuyển quyền sở hữu (bán, tặng cho) nhà ở đang cho thuê cho người khác được bảo vệ như thế nào?",
        "ground_truth_answer": "Theo khoản 2 Điều 173 Luật Nhà ở 2023: Trường hợp chủ sở hữu nhà ở chuyển quyền sở hữu nhà ở đang cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được 'tiếp tục thuê đến hết hạn hợp đồng'. Chủ sở hữu mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê nhà ở đã giao kết trước đó với bên thuê, trừ trường hợp các bên có thỏa thuận khác. Chủ sở hữu cũ có trách nhiệm thông báo trước bằng văn bản cho bên thuê biết về việc chuyển quyền sở hữu nhà ở.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 173,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp chủ sở hữu chuyển quyền sở hữu nhà ở đang cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được tiếp tục thuê đến hết hạn hợp đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê nhà ở đã giao kết trước đó, trừ trường hợp các bên có thỏa thuận khác."
            }
        ],
        "keywords": ["bán nhà đang cho thuê", "tiếp tục thuê đến hết hạn", "chủ mới tiếp tục hợp đồng", "khoản 2 Điều 173 Luật Nhà ở 2023"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art173"],
        "expected_answer_points": [
            "Bên thuê được quyền tiếp tục thuê nhà đến hết hạn hợp đồng theo khoản 2 Điều 173 Luật Nhà ở 2023.",
            "Chủ sở hữu mới có trách nhiệm kế thừa và thực hiện hợp đồng thuê đã ký kết.",
            "Chủ cũ không được tự ý đuổi khách thuê với lý do đã bán nhà."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu quyền bảo vệ bên thuê khi nhà thuê bị chuyển nhượng chủ sở hữu theo Điều 173."
        }
    },
    {
        "id": "TT_016",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Biểu giá bán lẻ điện sinh hoạt 6 bậc thang hiện hành được quy định tại văn bản nào và mức giá của từng bậc (chưa bao gồm VAT) là bao nhiêu?",
        "ground_truth_answer": "Biểu giá bán lẻ điện sinh hoạt hiện hành được quy định tại Quyết định 2699/QĐ-BCT ngày 11/10/2024 của Bộ Công Thương quy định về giá bán điện (thay thế Quyết định 2941/QĐ-BCT). Mức giá bán lẻ điện sinh hoạt 6 bậc thang (chưa bao gồm thuế GTGT) như sau: Bậc 1 (từ 0 - 50 kWh): 1.893 đồng/kWh; Bậc 2 (từ 51 - 100 kWh): 1.956 đồng/kWh; Bậc 3 (từ 101 - 200 kWh): 2.271 đồng/kWh; Bậc 4 (từ 201 - 300 kWh): 2.860 đồng/kWh; Bậc 5 (từ 301 - 400 kWh): 3.197 đồng/kWh; Bậc 6 (từ 401 kWh trở lên): 3.302 đồng/kWh.",
        "ground_truth_articles": [
            {
                "law_id": "2699/QĐ-BCT",
                "article_number": 1,
                "clause": None,
                "point": None,
                "annex": "Biểu giá bán lẻ điện",
                "supporting_quote": "Biểu giá bán lẻ điện sinh hoạt: Bậc 1: Cho kWh từ 0 - 50: 1.893 đồng/kWh; Bậc 2: Cho kWh từ 51 - 100: 1.956 đồng/kWh; Bậc 3: Cho kWh từ 101 - 200: 2.271 đồng/kWh; Bậc 4: Cho kWh từ 201 - 300: 2.860 đồng/kWh; Bậc 5: Cho kWh từ 301 - 400: 3.197 đồng/kWh; Bậc 6: Cho kWh từ 401 trở lên: 3.302 đồng/kWh."
            }
        ],
        "keywords": ["biểu giá điện 6 bậc", "Quyết định 2699/QĐ-BCT", "11/10/2024", "Bậc 1 1.893", "Bậc 3 2.271", "Bậc 6 3.302"],
        "relevant_chunk_ids": ["housing_2699_q_bct_art1"],
        "expected_answer_points": [
            "Căn cứ Quyết định 2699/QĐ-BCT ban hành ngày 11/10/2024.",
            "Nêu đầy đủ 6 bậc thang: Bậc 1: 1.893đ, Bậc 2: 1.956đ, Bậc 3: 2.271đ, Bậc 4: 2.860đ, Bậc 5: 3.197đ, Bậc 6: 3.302đ/kWh.",
            "Lưu ý các mức giá trên chưa bao gồm thuế GTGT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu biểu giá bán lẻ điện 6 bậc thang hiện hành theo Quyết định 2699/QĐ-BCT."
        }
    },
    {
        "id": "TT_017",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Quy định về cấp định mức điện sinh hoạt cho sinh viên, người lao động thuê nhà trọ có hợp đồng thuê từ 12 tháng trở lên và có đăng ký tạm trú được tính như thế nào?",
        "ground_truth_answer": "Theo khoản 4 Điều 1 Thông tư 25/2018/TT-BCT của Bộ Công Thương: Đối với người thuê nhà để ở có thời hạn thuê từ 12 tháng trở lên và có đăng ký tạm trú, chủ nhà trực tiếp ký hợp đồng mua bán điện hoặc đại diện người thuê nhà ký hợp đồng mua bán điện. Định mức sử dụng điện sinh hoạt được tính như sau: Cứ 04 người được tính là 01 hộ sử dụng điện để áp dụng giá bán lẻ điện sinh hoạt 6 bậc thang. Trường hợp số người lẻ không đủ 4 người: 01 người được tính là 1/4 định mức, 02 người tính là 1/2 định mức, 03 người tính là 3/4 định mức của hộ sử dụng điện.",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp người thuê nhà có hợp đồng thuê nhà từ 12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực tiếp ký hợp đồng mua bán điện hoặc đại diện người thuê nhà ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện của chủ nhà); Cứ 04 người được tính là một hộ sử dụng điện để áp dụng giá bán lẻ điện sinh hoạt..."
            }
        ],
        "keywords": ["định mức điện", "hợp đồng thuê 12 tháng", "đăng ký tạm trú", "4 người 1 hộ định mức", "Thông tư 25/2018/TT-BCT"],
        "relevant_chunk_ids": ["housing_25_2018_tt_bct_art1_c3_4"],
        "expected_answer_points": [
            "Điều kiện: có hợp đồng thuê nhà từ 12 tháng trở lên và có đăng ký tạm trú.",
            "Cách tính định mức: cứ 04 người được tính là 01 hộ sử dụng điện theo biểu giá 6 bậc thang.",
            "Căn cứ khoản 4 Điều 1 Thông tư 25/2018/TT-BCT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu cách tính định mức điện 4 người 1 hộ cho người thuê trọ dài hạn."
        }
    },
    {
        "id": "TT_018",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Trường hợp người thuê nhà trọ có thời hạn hợp đồng dưới 12 tháng hoặc chủ nhà không kê khai được đầy đủ số người thì mức giá điện bán lẻ được tính theo quy định nào?",
        "ground_truth_answer": "Theo khoản 4 Điều 1 Thông tư 25/2018/TT-BCT: Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ nhà không thực hiện kê khai được đầy đủ số người sử dụng điện thì bên bán điện áp dụng giá bán lẻ điện sinh hoạt của bậc 3 (từ 101 - 200 kWh) cho toàn bộ sản lượng điện đo đếm được tại công tơ. Chủ nhà có trách nhiệm thu tiền điện của người thuê nhà đúng theo mức giá này, không được thu thêm chênh lệch.",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp thời hạn cho thuê nhà dưới 12 tháng và chủ nhà không thực hiện kê khai được đầy đủ số người sử dụng điện thì áp dụng giá bán lẻ điện sinh hoạt của bậc 3: từ 101 - 200 kWh cho toàn bộ sản lượng điện đo đếm được tại công tơ."
            }
        ],
        "keywords": ["thuê nhà dưới 12 tháng", "không kê khai đủ người", "áp giá điện bậc 3", "Thông tư 25/2018/TT-BCT"],
        "relevant_chunk_ids": ["housing_25_2018_tt_bct_art1_c3_4"],
        "expected_answer_points": [
            "Áp dụng giá bán lẻ điện sinh hoạt của Bậc 3 (từ 101 - 200 kWh) cho toàn bộ sản lượng điện tại công tơ.",
            "Áp dụng khi hợp đồng thuê dưới 12 tháng hoặc chủ nhà không kê khai đủ số người.",
            "Căn cứ khoản 4 Điều 1 Thông tư 25/2018/TT-BCT."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu quy định áp giá điện bậc 3 cho phòng trọ ngắn hạn theo Thông tư 25/2018/TT-BCT."
        }
    },
    {
        "id": "TT_019",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Mức giá bán lẻ điện sinh hoạt bậc 3 theo biểu giá hiện hành quy định tại Quyết định 2699/QĐ-BCT là bao nhiêu đồng/kWh?",
        "ground_truth_answer": "Theo Quyết định 2699/QĐ-BCT ngày 11/10/2024 của Bộ Công Thương, mức giá bán lẻ điện sinh hoạt của Bậc 3 (áp dụng cho lượng điện tiêu thụ từ 101 đến 200 kWh) là 2.271 đồng/kWh (mức giá này chưa bao gồm thuế giá trị gia tăng).",
        "ground_truth_articles": [
            {
                "law_id": "2699/QĐ-BCT",
                "article_number": 1,
                "clause": None,
                "point": None,
                "annex": "Biểu giá bán lẻ điện",
                "supporting_quote": "Bậc 3: Cho kWh từ 101 - 200: 2.271 đồng/kWh."
            }
        ],
        "keywords": ["giá điện bậc 3", "2.271 đồng/kWh", "Quyết định 2699/QĐ-BCT", "chưa bao gồm VAT"],
        "relevant_chunk_ids": ["housing_2699_q_bct_art1"],
        "expected_answer_points": [
            "Mức giá bán lẻ điện sinh hoạt Bậc 3 là 2.271 đồng/kWh.",
            "Mức giá này chưa bao gồm thuế GTGT.",
            "Căn cứ Quyết định 2699/QĐ-BCT áp dụng từ ngày 11/10/2024."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu mức giá điện bậc 3 hiện hành theo Quyết định 2699/QĐ-BCT."
        }
    },
    {
        "id": "TT_020",
        "domain": "thue_tro",
        "question_type": "direct",
        "question": "Nghĩa vụ hoàn trả tiền đặt cọc khi hợp đồng thuê nhà ở kết thúc đúng hạn mà không có vi phạm hợp đồng được quy định như thế nào?",
        "ground_truth_answer": "Theo khoản 2 Điều 328 Bộ luật Dân sự 2015, tiền đặt cọc có mục đích bảo đảm thực hiện hợp đồng. Khi hợp đồng thuê nhà ở kết thúc đúng thời hạn và bên thuê đã thực hiện đầy đủ các nghĩa vụ (trả đủ tiền thuê, bàn giao lại nhà đúng tình trạng trừ hao mòn tự nhiên theo Điều 482 BLDS), bên nhận đặt cọc (chủ nhà) có nghĩa vụ hoàn trả toàn bộ số tiền đặt cọc cho bên thuê. Chủ nhà không được tự ý giữ lại tiền đặt cọc hoặc lấy lý do nhà cũ tự nhiên sau thời gian sử dụng để khấu trừ tiền cọc trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 482,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả lại tài sản thuê trong tình trạng như khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình trạng đã thỏa thuận"
            }
        ],
        "keywords": ["hoàn trả tiền đặt cọc", "kết thúc hợp đồng thuê", "khoản 2 Điều 328 BLDS", "hao mòn tự nhiên", "Điều 482"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art328",
            "housing_91_2015_qh13_art482"
        ],
        "expected_answer_points": [
            "Chủ nhà có nghĩa vụ hoàn trả lại toàn bộ tiền đặt cọc cho người thuê theo khoản 2 Điều 328 BLDS.",
            "Người thuê bàn giao nhà đúng tình trạng ban đầu trừ hao mòn tự nhiên theo Điều 482 BLDS.",
            "Chủ nhà không được tự ý chiếm đoạt hoặc khấu trừ cọc khi không có vi phạm."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu nghĩa vụ hoàn trả tiền đặt cọc khi hợp đồng thuê chấm dứt bình thường."
        }
    },

    # =========================================================================
    # SCENARIO QUESTIONS (TT_021 - TT_040)
    # =========================================================================
    {
        "id": "TT_021",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Chị Mai thuê phòng trọ có hợp đồng thời hạn 1 năm, đã đặt cọc 3 triệu đồng. Sau khi hết hạn hợp đồng 1 năm, chị Mai dọn dẹp sạch sẽ và bàn giao lại phòng đúng hạn, không làm hư hỏng đồ đạc. Tuy nhiên, chủ nhà trọ viện cớ 'sơn tường phòng bị cũ đi theo thời gian' nên tuyên bố trừ toàn bộ 3 triệu đồng tiền cọc của chị Mai để sơn lại phòng. Cách xử lý của chủ nhà có đúng pháp luật không?",
        "ground_truth_answer": "Cách xử lý của chủ nhà là hoàn toàn trái pháp luật. Theo Điều 482 và Điều 477 Bộ luật Dân sự 2015, người thuê nhà có nghĩa vụ trả lại nhà trong tình trạng như khi nhận, 'trừ hao mòn tự nhiên'; việc sơn tường bị cũ đi sau 1 năm sử dụng bình thường là hao mòn tự nhiên do thời gian, thuộc trách nhiệm bảo trì của chủ nhà, không phải là hư hỏng do lỗi của người thuê. Căn cứ khoản 2 Điều 328 Bộ luật Dân sự 2015, khi hợp đồng đã hoàn thành đầy đủ nghĩa vụ, bên nhận đặt cọc bắt buộc phải trả lại tài sản đặt cọc cho bên đặt cọc. Việc chủ nhà giữ lại 3 triệu tiền cọc là hành vi chiếm giữ tài sản trái pháp luật; chị Mai có quyền yêu cầu hoàn trả đầy đủ số tiền cọc hoặc khởi kiện ra Tòa án.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng như đã thỏa thuận... phải sửa chữa những hư hỏng, khuyết tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên thuê phải tự sửa chữa."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 482,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả lại tài sản thuê trong tình trạng như khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình trạng đã thỏa thuận"
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 171,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng thuê nhà ở hết thời hạn"
            }
        ],
        "keywords": ["trừ cọc tiền sơn tường", "hao mòn tự nhiên", "trả lại tiền cọc", "Điều 328", "Điều 477", "Điều 482 BLDS"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art328",
            "housing_91_2015_qh13_art477",
            "housing_91_2015_qh13_art482",
            "housing_27_2023_qh15_art171"
        ],
        "expected_answer_points": [
            "Khẳng định chủ nhà trừ tiền cọc là trái pháp luật.",
            "Căn cứ Điều 482 BLDS 2015: sơn tường cũ đi là 'hao mòn tự nhiên', người thuê không có nghĩa vụ chịu chi phí này.",
            "Căn cứ khoản 2 Điều 328 BLDS 2015: hợp đồng hoàn thành thì tiền cọc phải được hoàn trả 100% cho chị Mai."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà trừ cọc trái luật viện cớ hao mòn tự nhiên (sơn tường cũ)."
        }
    },
    {
        "id": "TT_022",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Chủ nhà trọ gửi thông báo cho các bạn sinh viên đang thuê phòng: 'Từ tháng sau tiền điện sẽ tăng từ 3.000 đồng/kWh lên 4.500 đồng/kWh. Ai không đồng ý thì dọn đi trong vòng 3 ngày'. Thông báo này của chủ nhà có đúng pháp luật không?",
        "ground_truth_answer": "Thông báo của chủ nhà vi phạm pháp luật ở cả hai nội dung: 1) Về giá điện: Theo Thông tư 25/2018/TT-BCT và Quyết định 2699/QĐ-BCT, chủ nhà trọ không được thu tiền điện cao hơn giá nhà nước quy định; mức giá cao nhất của bậc thang điện sinh hoạt hiện nay là 3.302 đồng/kWh (chưa VAT) và giá bậc 3 là 2.271 đồng/kWh. Mức giá 4.500 đồng/kWh là hoàn toàn trái luật và bị xử phạt hành chính theo quy định về xử phạt trong lĩnh vực điện lực; 2) Về thời hạn yêu cầu dọn đi: Theo khoản 3 Điều 172 Luật Nhà ở 2023, bên đơn phương chấm dứt hợp đồng thuê nhà phải thông báo bằng văn bản cho bên kia biết trước ít nhất 30 ngày (trừ khi có thỏa thuận khác). Yêu cầu sinh viên dọn đi trong 3 ngày là hành vi đuổi người thuê trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Chủ nhà trọ có trách nhiệm thu tiền điện của người thuê nhà theo đúng giá bán lẻ điện trong hoá đơn tiền điện hàng tháng... Trường hợp không thể kê khai được số người thì áp dụng giá bán lẻ điện sinh hoạt của bậc 3... Nghiêm cấm thu tiền điện cao hơn quy định."
            },
            {
                "law_id": "2699/QĐ-BCT",
                "article_number": 1,
                "clause": None,
                "point": None,
                "annex": "Biểu giá bán lẻ điện",
                "supporting_quote": "Biểu giá bán lẻ điện sinh hoạt 6 bậc thang"
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày..."
            }
        ],
        "keywords": ["tăng giá điện 4.500 đồng", "đuổi đi trong 3 ngày", "báo trước ít nhất 30 ngày", "Thông tư 25/2018", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_25_2018_tt_bct_art1_c3_4",
            "housing_2699_q_bct_art1",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Áp giá điện 4.500đ/kWh là trái quy định Thông tư 25/2018/TT-BCT và Quyết định 2699/QĐ-BCT.",
            "Yêu cầu dọn đi trong 3 ngày vi phạm thời hạn báo trước ít nhất 30 ngày theo khoản 3 Điều 172 Luật Nhà ở 2023.",
            "Hành vi của chủ nhà là vi phạm pháp luật và không có giá trị thi hành."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống kết hợp vi phạm giá điện phòng trọ và vi phạm thời hạn báo trước đuổi khách thuê."
        }
    },
    {
        "id": "TT_023",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Tuấn đang thuê căn hộ chung cư mini với hợp đồng 1 năm (còn 6 tháng nữa mới hết hạn). Do có khách khác ngỏ ý trả giá thuê cao hơn 1 triệu đồng/tháng, chủ nhà yêu cầu anh Tuấn phải chuyển đi sau 3 ngày và hứa trả lại tiền cọc. Anh Tuấn không đồng ý thì bị chủ nhà khóa cửa bên ngoài. Hành vi của chủ nhà xử lý ra sao theo pháp luật?",
        "ground_truth_answer": "Hành vi của chủ nhà là vi phạm pháp luật dân sự và hình sự nghiêm trọng: 1) Về hợp đồng thuê: Việc chủ nhà đơn phương đuổi anh Tuấn vì lý do có người trả giá cao hơn không thuộc bất kỳ trường hợp nào được phép đơn phương chấm dứt hợp đồng quy định tại khoản 1 Điều 172 Luật Nhà ở 2023; đồng thời việc thông báo 3 ngày là vi phạm thời hạn báo trước 30 ngày (khoản 3 Điều 172). Đây là hành vi đơn phương chấm dứt hợp đồng trái pháp luật, chủ nhà phải bồi thường toàn bộ thiệt hại cho anh Tuấn; 2) Về hành vi khóa cửa phòng: Đây là hành vi xâm phạm chỗ ở bất hợp pháp, xâm phạm quyền bảo đảm sử dụng tài sản ổn định của người thuê (Điều 478 BLDS 2015). Anh Tuấn có quyền trình báo ngay cho Công an phường/xã để can thiệp mở khóa và xử lý hành vi xâm phạm chỗ ở của chủ nhà.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên thuê có một trong các hành vi sau đây..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản... biết trước ít nhất 30 ngày..."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định cho bên thuê."
            }
        ],
        "keywords": ["đuổi khách thuê vì giá cao", "khóa cửa phòng trọ", "xâm phạm chỗ ở", "Điều 172 Luật Nhà ở 2023", "Điều 478 BLDS"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art172",
            "housing_91_2015_qh13_art478"
        ],
        "expected_answer_points": [
            "Chủ nhà đơn phương chấm dứt hợp đồng trái pháp luật theo Điều 172 Luật Nhà ở 2023 (không có căn cứ luật định và vi phạm thời hạn 30 ngày).",
            "Hành vi khóa cửa là xâm phạm quyền sử dụng ổn định theo Điều 478 BLDS 2015 và có dấu hiệu xâm phạm chỗ ở.",
            "Anh Tuấn có quyền báo Công an phường và yêu cầu bồi thường thiệt hại."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà tự ý đuổi khách thuê và khóa cửa trái luật."
        }
    },
    {
        "id": "TT_024",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Phòng trọ của bạn Hương bị dột mái nghiêm trọng mỗi khi trời mưa lớn làm ướt hỏng tài sản. Hương đã chụp ảnh gửi tin nhắn và thông báo bằng văn bản cho chủ nhà 3 lần trong vòng 1 tháng yêu cầu sửa chữa mái nhà nhưng chủ nhà bỏ mặc không phản hồi. Hương quyết định tự thuê thợ sửa mái hết 1.500.000 đồng (có hóa đơn) và trừ số tiền này vào tiền thuê nhà tháng sau. Hành động của Hương có đúng luật không?",
        "ground_truth_answer": "Hành động của bạn Hương là hoàn toàn đúng pháp luật. Căn cứ khoản 1 Điều 477 Bộ luật Dân sự 2015, bên cho thuê có nghĩa vụ sửa chữa những hư hỏng, khuyết tật lớn của tài sản thuê để bảo đảm giá trị sử dụng. Theo quy định pháp luật dân sự và điểm a khoản 2 Điều 172 Luật Nhà ở 2023, trường hợp tài sản thuê bị hư hỏng mà bên thuê đã thông báo hợp lý nhưng bên cho thuê không sửa chữa hoặc chậm sửa chữa, bên thuê có quyền tự sửa chữa và yêu cầu bên cho thuê thanh toán chi phí thực tế hợp lý hoặc khấu trừ trực tiếp chi phí sửa chữa đó vào tiền thuê nhà. Do Hương đã thông báo 3 lần và có hóa đơn chứng từ sửa chữa thực tế, việc Hương trừ 1.500.000 đồng vào tiền thuê là hoàn toàn hợp pháp.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng như đã thỏa thuận... phải sửa chữa những hư hỏng, khuyết tật của tài sản thuê, trừ hư hỏng nhỏ mà theo tập quán bên thuê phải tự sửa chữa."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 2,
                "point": "a",
                "annex": None,
                "supporting_quote": "Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên cho thuê nhà ở có một trong các hành vi sau đây: a) Không sửa chữa nhà ở khi có hư hỏng nặng;"
            }
        ],
        "keywords": ["tự sửa mái dột trừ tiền thuê", "chủ nhà không sửa chữa", "nghĩa vụ bảo đảm giá trị sử dụng", "Điều 477 BLDS 2015", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art477",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Khẳng định hành động của Hương là đúng quy định pháp luật.",
            "Căn cứ Điều 477 BLDS 2015: chủ nhà có nghĩa vụ sửa chữa hư hỏng lớn của nhà thuê.",
            "Khi chủ nhà không sửa chữa sau nhiều lần thông báo, người thuê có quyền tự sửa chữa và trừ chi phí hợp lý vào tiền thuê."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bên thuê tự sửa chữa hư hỏng dột mái và trừ tiền thuê khi chủ nhà không sửa theo Điều 477 BLDS."
        }
    },
    {
        "id": "TT_025",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Hợp đồng thuê nhà ở giữa ông Bình và anh Lâm có thời hạn 2 năm với giá thuê cố định là 5 triệu đồng/tháng, hợp đồng không có bất kỳ điều khoản nào quy định về việc điều chỉnh giá thuê. Sau 8 tháng, ông Bình thông báo do lạm phát thị trường nên giá thuê sẽ tăng lên 6,5 triệu đồng/tháng (tăng 30%). Anh Lâm không đồng ý thì ông Bình đe dọa chấm dứt hợp đồng. Ông Bình có quyền đơn phương tăng giá và chấm dứt hợp đồng không?",
        "ground_truth_answer": "Ông Bình hoàn toàn không có quyền đơn phương tăng giá thuê và không có quyền chấm dứt hợp đồng trong trường hợp này. Theo Điều 473 Bộ luật Dân sự 2015 và Điều 170 Luật Nhà ở 2023, giá thuê nhà ở do các bên thỏa thuận và có hiệu lực ràng buộc trong suốt thời hạn hợp đồng nếu không có thỏa thuận điều chỉnh giá. Việc ông Bình tự ý tăng 30% giá thuê mà không được anh Lâm đồng ý là vi phạm hợp đồng. Mặt khác, theo điểm b khoản 2 Điều 172 Luật Nhà ở 2023, hành vi tự ý tăng giá thuê bất hợp lý của chủ nhà là căn cứ để bên thuê (anh Lâm) có quyền đơn phương chấm dứt hợp đồng, chứ chủ nhà không có quyền lấy lý do này để đuổi người thuê. Nếu ông Bình tự ý đuổi anh Lâm thì ông Bình phải chịu trách nhiệm bồi thường do chấm dứt hợp đồng trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 473,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê tài sản do các bên thỏa thuận hoặc do người thứ ba xác định theo yêu cầu của các bên, trừ trường hợp luật có quy định khác."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 170,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê nhà ở do các bên thỏa thuận..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "Bên thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên cho thuê nhà ở có một trong các hành vi sau đây: ... b) Tăng giá thuê nhà ở bất hợp lý hoặc tăng giá thuê mà không thông báo trước cho bên thuê theo thỏa thuận"
            }
        ],
        "keywords": ["tự ý tăng giá thuê 30%", "hợp đồng 2 năm cố định", "không được đơn phương tăng giá", "Điều 473 BLDS 2015", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art473",
            "housing_27_2023_qh15_art170",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Khẳng định ông Bình không có quyền tự ý tăng giá thuê khi hợp đồng không có thỏa thuận điều chỉnh.",
            "Căn cứ Điều 473 BLDS và Điều 170 Luật Nhà ở: giá thuê thỏa thuận có tính ràng buộc pháp lý.",
            "Hành vi tăng giá bất hợp lý là vi phạm hợp đồng; ông Bình không có quyền chấm dứt hợp đồng và đuổi anh Lâm."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà tự ý tăng giá thuê nhà vượt quá thỏa thuận hợp đồng."
        }
    },
    {
        "id": "TT_026",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Chị Thu thuê nhà ở theo hợp đồng 1 năm, tiền đặt cọc là 4 triệu đồng. Sau 6 tháng, do chị Thu phải chuyển công tác vào TP. Hồ Chí Minh nên chị Thu gửi văn bản thông báo trước 30 ngày cho chủ nhà xin chấm dứt hợp đồng trước hạn. Trong hợp đồng thuê không có điều khoản phạt tiền cọc nếu báo trước 30 ngày. Chủ nhà tuyên bố tịch thu toàn bộ 4 triệu tiền cọc vì chị chuyển đi trước hạn 1 năm. Chủ nhà có quyền giữ tiền cọc của chị Thu không?",
        "ground_truth_answer": "Chủ nhà không có quyền tự ý chiếm đoạt toàn bộ tiền cọc nếu hợp đồng không có thỏa thuận phạt cọc khi đơn phương chấm dứt. Theo khoản 3 Điều 172 Luật Nhà ở 2023, việc chấm dứt hợp đồng phải báo trước ít nhất 30 ngày; chị Thu đã tuân thủ thời hạn báo trước 30 ngày bằng văn bản. Theo khoản 2 Điều 328 Bộ luật Dân sự 2015, tài sản đặt cọc chỉ bị mất nếu bên đặt cọc 'từ chối giao kết hoặc thực hiện hợp đồng' theo các điều khoản cam kết vi phạm. Nếu trong hợp đồng hai bên không có thỏa thuận về việc mất tiền đặt cọc trong trường hợp người thuê chấm dứt trước hạn có báo trước đủ 30 ngày, thì hành vi của chị Thu không bị coi là vi phạm điều khoản phạt cọc; sau khi khấu trừ tiền nhà và tiền dịch vụ đến ngày chuyển đi, chủ nhà phải hoàn trả số tiền đặt cọc còn lại cho chị Thu.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc... trừ trường hợp có thỏa thuận khác."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày..."
            }
        ],
        "keywords": ["chấm dứt trước hạn báo trước 30 ngày", "mất tiền cọc", "không có điều khoản phạt", "Điều 328 BLDS", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art328",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Việc xử lý tiền cọc căn cứ theo thỏa thuận cụ thể trong hợp đồng thuê và Điều 328 BLDS.",
            "Chị Thu đã tuân thủ thời hạn thông báo trước 30 ngày theo khoản 3 Điều 172 Luật Nhà ở 2023.",
            "Nếu hợp đồng không quy định mất cọc khi báo trước đúng hạn thì chủ nhà không được quyền tự ý chiếm đoạt toàn bộ tiền cọc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống đơn phương chấm dứt HĐ thuê nhà báo trước 30 ngày và tranh chấp hoàn trả tiền cọc."
        }
    },
    {
        "id": "TT_027",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Chủ nhà trọ muốn lấy lại phòng để sửa chữa bán nhà nhưng người thuê không chịu dời đi trước hạn hợp đồng. Chủ nhà liền cắt toàn bộ đường cấp điện và nước sinh hoạt vào phòng trọ để ép người thuê phải tự bỏ đi. Hành vi cắt điện nước ép người thuê rời đi của chủ nhà có vi phạm pháp luật không?",
        "ground_truth_answer": "Hành vi của chủ nhà là vi phạm pháp luật nghiêm trọng. Căn cứ khoản 1 Điều 478 Bộ luật Dân sự 2015, bên cho thuê có nghĩa vụ 'bảo đảm quyền sử dụng tài sản ổn định cho bên thuê'. Việc cắt điện, nước sinh hoạt thiết yếu nhằm tước đoạt điều kiện sinh sống tối thiểu của người thuê là hành vi xâm phạm quyền sử dụng tài sản hợp pháp và cản trở trái phép quyền chỗ ở của công dân. Ngoài ra, việc chủ nhà muốn lấy lại nhà để bán không thuộc các căn cứ được đơn phương chấm dứt hợp đồng theo khoản 1 Điều 172 Luật Nhà ở 2023. Người thuê có quyền làm đơn trình báo UBND cấp xã hoặc Công an xã/phường để lập biên bản xử phạt vi phạm hành chính đối với chủ nhà và buộc khôi phục lại hệ thống điện nước ngay lập tức.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định cho bên thuê."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê nhà ở có quyền đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở khi bên thuê có một trong các hành vi sau đây..."
            }
        ],
        "keywords": ["cắt điện nước phòng trọ", "ép người thuê dời đi", "Điều 478 BLDS 2015", "xâm phạm quyền sử dụng ổn định", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art478",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Khẳng định hành vi cắt điện nước để ép người thuê chuyển đi là vi phạm pháp luật.",
            "Vi phạm nghĩa vụ bảo đảm quyền sử dụng tài sản ổn định theo Điều 478 BLDS 2015.",
            "Chủ nhà không có căn cứ đơn phương chấm dứt theo Điều 172 Luật Nhà ở 2023 và người thuê có quyền báo chính quyền can thiệp."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà cắt điện nước sinh hoạt xâm phạm quyền sử dụng ổn định của bên thuê."
        }
    },
    {
        "id": "TT_028",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Long thuê nhà ở của bà Năm, cam kết trả tiền thuê vào ngày mùng 5 hàng tháng. Từ tháng 7 đến tháng 10 (liên tiếp 3 tháng), anh Long không đóng tiền thuê nhà, cũng không phản hồi điện thoại và tin nhắn nhắc nợ của bà Năm mà không có bất kỳ lý do bất khả kháng nào. Bà Năm có quyền đơn phương chấm dứt hợp đồng và yêu cầu anh Long bàn giao lại nhà không?",
        "ground_truth_answer": "Bà Năm hoàn toàn có quyền đơn phương chấm dứt hợp đồng thuê nhà và yêu cầu anh Long trả lại nhà. Căn cứ điểm a khoản 1 Điều 172 Luật Nhà ở 2023, bên cho thuê nhà ở có quyền đơn phương chấm dứt hợp đồng khi bên thuê có hành vi 'Không trả tiền thuê nhà ở theo thỏa thuận từ 03 tháng trở lên mà không có lý do chính đáng'. Tuy nhiên, để thực hiện quyền này đúng luật, bà Năm phải gửi thông báo bằng văn bản cho anh Long biết trước ít nhất 30 ngày về việc chấm dứt hợp đồng theo khoản 3 Điều 172. Sau thời hạn 30 ngày kể từ ngày thông báo, hợp đồng thuê nhà chính thức chấm dứt và anh Long có nghĩa vụ bàn giao lại nhà và thanh toán toàn bộ số tiền thuê còn nợ theo Điều 481, 482 BLDS 2015.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "a",
                "annex": None,
                "supporting_quote": "Không trả tiền thuê nhà ở theo thỏa thuận từ 03 tháng trở lên mà không có lý do chính đáng"
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày..."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 481,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả đủ tiền thuê theo đúng thời hạn đã thỏa thuận"
            }
        ],
        "keywords": ["không trả tiền nhà 3 tháng", "đơn phương chấm dứt hợp đồng", "báo trước ít nhất 30 ngày", "điểm a khoản 1 Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art172",
            "housing_91_2015_qh13_art481"
        ],
        "expected_answer_points": [
            "Khẳng định bà Năm có quyền đơn phương chấm dứt hợp đồng theo điểm a khoản 1 Điều 172 Luật Nhà ở 2023.",
            "Bà Năm bắt buộc phải thông báo bằng văn bản trước ít nhất 30 ngày theo khoản 3 Điều 172.",
            "Anh Long có nghĩa vụ trả toàn bộ tiền nợ và bàn giao lại nhà theo Điều 481, 482 BLDS 2015."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bên cho thuê đơn phương chấm dứt hợp đồng do bên thuê nợ tiền nhà từ 3 tháng trở lên."
        }
    },
    {
        "id": "TT_029",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Việt thuê một phòng trọ khép kín rộng 30m2. Sau khi ở được 2 tháng, anh Việt tự ý ngăn đôi căn phòng bằng vách thạch cao và cho 2 người bạn khác vào ở ghép để thu tiền phòng hàng tháng mà không hỏi ý kiến hay có sự đồng ý của chủ nhà. Khi chủ nhà phát hiện yêu cầu chấm dứt hợp đồng, anh Việt cho rằng mình đã trả tiền trọn gói nên có quyền sử dụng tùy ý. Ai đúng ai sai trong tranh chấp này?",
        "ground_truth_answer": "Chủ nhà đúng, anh Việt sai hoàn toàn. Hành vi của anh Việt vi phạm pháp luật ở 2 điểm: 1) Tự ý cho thuê lại nhà: Theo Điều 475 Bộ luật Dân sự 2015 và điểm d khoản 1 Điều 172 Luật Nhà ở 2023, bên thuê chỉ được quyền cho thuê lại tài sản nếu được bên cho thuê đồng ý; hành vi tự ý cho thuê lại là căn cứ để chủ nhà đơn phương chấm dứt hợp đồng; 2) Tự ý cải tạo, ngăn vách nhà ở: Theo điểm c khoản 1 Điều 172 Luật Nhà ở 2023, hành vi tự ý đục phá, cơi nới, cải tạo nhà ở đang thuê mà không có sự đồng ý của bên cho thuê cũng là căn cứ để bên cho thuê đơn phương chấm dứt hợp đồng. Do đó, chủ nhà có toàn quyền đơn phương chấm dứt hợp đồng (thông báo trước 30 ngày) và yêu cầu anh Việt tháo dỡ vách ngăn, khôi phục lại hiện trạng ban đầu theo Điều 482 BLDS 2015.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 475,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê có quyền cho thuê lại tài sản mà mình đã thuê, nếu được bên cho thuê đồng ý."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "c",
                "annex": None,
                "supporting_quote": "Tự ý đục phá, cơi nới, cải tạo, phá dỡ nhà ở đang thuê"
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "d",
                "annex": None,
                "supporting_quote": "Cho mượn, cho ở nhờ, cho thuê lại nhà ở đang thuê mà không có sự đồng ý của bên cho thuê"
            }
        ],
        "keywords": ["tự ý ngăn phòng cho thuê lại", "không có sự đồng ý", "Điều 475 BLDS 2015", "điểm c điểm d khoản 1 Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art475",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Chủ nhà đúng, anh Việt sai.",
            "Anh Việt vi phạm quy định cho thuê lại không được phép theo Điều 475 BLDS và điểm d khoản 1 Điều 172 Luật Nhà ở 2023.",
            "Anh Việt vi phạm hành vi tự ý cải tạo, ngăn phòng theo điểm c khoản 1 Điều 172.",
            "Chủ nhà có quyền đơn phương chấm dứt hợp đồng và buộc khôi phục tình trạng ban đầu."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống tự ý ngăn vách cải tạo và cho thuê lại phòng trọ trái phép."
        }
    },
    {
        "id": "TT_030",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Kiên ký hợp đồng thuê nhà nguyên căn thời hạn 3 năm để ở cùng gia đình. Mới ở được 1 năm thì chủ nhà thông báo đã bán căn nhà cho một người khác và yêu cầu gia đình anh Kiên phải dọn đi trong vòng 1 tháng để giao nhà cho chủ mới. Gia đình anh Kiên có bắt buộc phải dọn đi không?",
        "ground_truth_answer": "Gia đình anh Kiên hoàn toàn không bắt buộc phải dọn đi. Căn cứ khoản 2 Điều 173 Luật Nhà ở 2023: 'Trường hợp chủ sở hữu chuyển quyền sở hữu nhà ở đang cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được tiếp tục thuê đến hết hạn hợp đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê nhà ở đã giao kết trước đó, trừ trường hợp các bên có thỏa thuận khác'. Vì hợp đồng của anh Kiên vẫn còn thời hạn 2 năm, anh Kiên có quyền tiếp tục sinh sống và thuê căn nhà đến hết thời hạn 3 năm. Người mua nhà mới phải kế thừa toàn bộ quyền và nghĩa vụ của chủ nhà cũ và không được quyền ép anh Kiên dọn đi trước hạn.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 173,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp chủ sở hữu chuyển quyền sở hữu nhà ở đang cho thuê cho người khác mà thời hạn thuê nhà ở vẫn còn thì bên thuê nhà ở được tiếp tục thuê đến hết hạn hợp đồng; chủ sở hữu nhà ở mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê nhà ở đã giao kết trước đó, trừ trường hợp các bên có thỏa thuận khác."
            }
        ],
        "keywords": ["chủ nhà bán nhà", "tiếp tục thuê 2 năm", "chủ mới kế thừa hợp đồng", "khoản 2 Điều 173 Luật Nhà ở 2023"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art173"],
        "expected_answer_points": [
            "Gia đình anh Kiên không phải dọn đi.",
            "Căn cứ khoản 2 Điều 173 Luật Nhà ở 2023: bên thuê được tiếp tục thuê đến hết hạn hợp đồng 3 năm.",
            "Chủ sở hữu mới có trách nhiệm tiếp tục thực hiện hợp đồng thuê đã ký kết trước đó."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bảo vệ quyền tiếp tục thuê nhà đến hết hạn hợp đồng khi chủ nhà chuyển nhượng tài sản."
        }
    },
    {
        "id": "TT_031",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Chị Thảo thuê phòng trọ khép kín, chủ nhà giữ một chìa khóa dự phòng và thường xuyên tự ý mở cửa vào phòng của chị Thảo khi chị đi làm vắng với lý do 'kiểm tra an toàn phòng cháy chữa cháy và vệ sinh phòng'. Chị Thảo nhiều lần phản đối nhưng chủ nhà cho rằng đây là nhà của mình nên có quyền vào kiểm tra bất cứ lúc nào. Việc làm của chủ nhà có đúng pháp luật không?",
        "ground_truth_answer": "Việc làm của chủ nhà là hoàn toàn trái pháp luật. Theo khoản 1 Điều 478 Bộ luật Dân sự 2015, bên cho thuê có nghĩa vụ 'bảo đảm quyền sử dụng tài sản ổn định cho bên thuê' và không được có hành vi cản trở, xâm phạm trái pháp luật đến quyền sử dụng của bên thuê. Đồng thời, theo Hiến pháp 2013 và Điều 22 Bộ luật Dân sự 2015, quyền bất khả xâm phạm về chỗ ở là quyền cơ bản của công dân; chỗ ở hợp pháp bao gồm cả nhà ở, phòng trọ thuê hợp pháp. Chủ nhà chỉ được vào phòng trọ khi có sự đồng ý của người thuê hoặc trong tình huống khẩn cấp (như hỏa hoạn, ngập nước khẩn cấp). Việc tự ý mở khóa vào phòng riêng khi người thuê vắng mặt là hành vi xâm phạm chỗ ở bất hợp pháp; chị Thảo có quyền thay ổ khóa mới (hoặc yêu cầu chủ nhà không tái phạm) và trình báo cơ quan công an xử lý nếu tiếp diễn.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định cho bên thuê."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 170,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Quyền và nghĩa vụ của các bên trong hợp đồng thuê nhà ở"
            }
        ],
        "keywords": ["chủ nhà tự ý mở cửa phòng", "xâm phạm chỗ ở riêng tư", "quyền sử dụng ổn định", "Điều 478 BLDS 2015"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art478",
            "housing_27_2023_qh15_art170"
        ],
        "expected_answer_points": [
            "Khẳng định chủ nhà tự ý vào phòng là trái pháp luật.",
            "Vi phạm nghĩa vụ bảo đảm quyền sử dụng ổn định theo Điều 478 BLDS 2015.",
            "Xâm phạm quyền bất khả xâm phạm về chỗ ở của người thuê hợp pháp; chủ nhà chỉ được vào khi có sự đồng ý của người thuê."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà tự ý mở cửa vào phòng trọ xâm phạm quyền bất khả xâm phạm về chỗ ở."
        }
    },
    {
        "id": "TT_032",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Tuấn vô ý va quẹt làm vỡ một tấm gương phòng tắm trong phòng trọ. Tấm gương cùng loại trên thị trường có giá 400.000 đồng bao gồm cả công lắp đặt. Tuy nhiên, chủ nhà trọ yêu cầu anh Tuấn phải đền bù 2.500.000 đồng thì mới cho tiếp tục thuê nhà. Yêu cầu mức bồi thường của chủ nhà có căn cứ pháp luật không?",
        "ground_truth_answer": "Yêu cầu bồi thường 2.500.000 đồng của chủ nhà là không có căn cứ pháp luật. Theo Điều 479 và Điều 13 Bộ luật Dân sự 2015: Người thuê nhà làm mất mát, hư hỏng tài sản thuê thì có nghĩa vụ bồi thường thiệt hại; tuy nhiên, nguyên tắc bồi thường thiệt hại trong pháp luật dân sự là bồi thường theo 'thiệt hại thực tế phát sinh'. Do giá trị tấm gương và chi phí lắp đặt thực tế chỉ là 400.000 đồng, mức thiệt hại thực tế tối đa chỉ là 400.000 đồng. Việc chủ nhà đòi bồi thường gấp hơn 6 lần giá trị thực tế là hành vi lạm dụng yêu cầu bồi thường trái luật. Anh Tuấn có quyền tự mua và thuê thợ lắp lại tấm gương cùng loại, hoặc chỉ bồi thường đúng số tiền 400.000 đồng theo hóa đơn thực tế.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 479,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải bảo quản tài sản thuê, phải bảo dưỡng và sửa chữa nhỏ; nếu làm mất, hư hỏng thì phải bồi thường."
            }
        ],
        "keywords": ["bồi thường vỡ gương phòng trọ", "thiệt hại thực tế", "Điều 479 BLDS 2015", "đòi đền gấp nhiều lần"],
        "relevant_chunk_ids": ["housing_91_2015_qh13_art479"],
        "expected_answer_points": [
            "Khẳng định yêu cầu đền bù 2.500.000đ của chủ nhà là trái nguyên tắc pháp luật dân sự.",
            "Căn cứ Điều 479 BLDS 2015: nghĩa vụ bồi thường căn cứ vào mức thiệt hại thực tế phát sinh (400.000đ).",
            "Anh Tuấn chỉ có nghĩa vụ bồi hoàn giá trị thực tế tương đương hoặc khôi phục lại hiện trạng tấm gương."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống nguyên tắc bồi thường thiệt hại thực tế khi làm hỏng tài sản phòng trọ theo Điều 479 BLDS."
        }
    },
    {
        "id": "TT_033",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Hai bên giao kết hợp đồng thuê căn hộ chung cư mini bằng văn bản viết tay, có đầy đủ chữ ký của bên cho thuê và bên thuê nhưng không đi công chứng, chứng thực tại UBND hay văn phòng công chứng. Sau 3 tháng, chủ nhà cho rằng hợp đồng viết tay không công chứng nên vô hiệu và đuổi người thuê đi. Hợp đồng thuê nhà viết tay này có giá trị pháp lý không?",
        "ground_truth_answer": "Hợp đồng thuê nhà viết tay có đầy đủ chữ ký của hai bên hoàn toàn có giá trị pháp lý ràng buộc. Theo khoản 2 Điều 164 Luật Nhà ở 2023, hợp đồng cho thuê nhà ở giữa các cá nhân 'không bắt buộc phải công chứng, chứng thực hợp đồng, trừ trường hợp các bên có nhu cầu'. Hợp đồng về nhà ở chỉ bắt buộc phải được lập thành văn bản (Điều 163). Theo khoản 3 Điều 164, thời điểm có hiệu lực của hợp đồng là thời điểm ký kết (trừ khi có thỏa thuận khác). Do đó, hợp đồng thuê nhà viết tay giữa hai bên hoàn toàn có hiệu lực pháp luật; chủ nhà lấy lý do không công chứng để tuyên bố hợp đồng vô hiệu và đuổi khách thuê là trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 163,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng về nhà ở do các bên thỏa thuận và phải được lập thành văn bản bao gồm các nội dung sau đây..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 164,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp cho thuê, cho mượn, cho ở nhờ, ủy quyền quản lý nhà ở thì không bắt buộc phải công chứng, chứng thực hợp đồng, trừ trường hợp các bên có nhu cầu."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 164,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp hợp đồng không thuộc diện quy định tại điểm a khoản này thì thời điểm có hiệu lực của hợp đồng do các bên thỏa thuận; trường hợp các bên không có thỏa thuận thì thời điểm có hiệu lực của hợp đồng là thời điểm ký kết hợp đồng."
            }
        ],
        "keywords": ["hợp đồng thuê viết tay", "không công chứng vẫn có hiệu lực", "khoản 2 khoản 3 Điều 164 Luật Nhà ở 2023", "Điều 163"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art163",
            "housing_27_2023_qh15_art164"
        ],
        "expected_answer_points": [
            "Khẳng định hợp đồng viết tay có đầy đủ chữ ký là hoàn toàn có giá trị pháp lý.",
            "Căn cứ khoản 2 Điều 164 Luật Nhà ở 2023: hợp đồng thuê nhà ở không bắt buộc công chứng, chứng thực.",
            "Hiệu lực phát sinh từ thời điểm ký kết theo khoản 3 Điều 164; chủ nhà không được quyền đơn phương hủy hợp đồng."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống khẳng định hiệu lực pháp lý của hợp đồng thuê nhà không qua công chứng theo Luật Nhà ở 2023."
        }
    },
    {
        "id": "TT_034",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Bạn Cường thỏa thuận thuê một phòng trọ và đặt cọc 2 triệu đồng để giữ phòng, hai bên viết giấy biên nhận cọc hẹn đúng ngày 01/09 sẽ đến ký hợp đồng và nhận bàn giao phòng. Đúng ngày 01/09, Cường đến nhận phòng thì chủ nhà thông báo đã cho người khác thuê mất từ hôm qua và chỉ đồng ý trả lại đúng 2 triệu tiền cọc. Cách giải quyết của chủ nhà có đúng quy định về đặt cọc không?",
        "ground_truth_answer": "Cách giải quyết của chủ nhà là không đúng quy định pháp luật về đặt cọc. Căn cứ khoản 2 Điều 328 Bộ luật Dân sự 2015: 'Nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thỏa thuận khác'. Vì chủ nhà đã nhận cọc nhưng tự ý cho người khác thuê (từ chối giao kết hợp đồng với Cường), chủ nhà đã vi phạm nghĩa vụ đặt cọc. Do đó, ngoài việc phải hoàn trả lại 2 triệu tiền cọc ban đầu, chủ nhà còn bắt buộc phải trả thêm cho Cường một khoản tiền phạt cọc tương đương 2 triệu đồng nữa (tổng cộng chủ nhà phải trả cho Cường là 4 triệu đồng), trừ khi trong giấy đặt cọc hai bên có thỏa thuận khác.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thỏa thuận khác."
            }
        ],
        "keywords": ["chủ nhà bẻ cọc", "phạt cọc gấp đôi", "trả cọc và tiền tương đương", "khoản 2 Điều 328 BLDS 2015"],
        "relevant_chunk_ids": ["housing_91_2015_qh13_art328"],
        "expected_answer_points": [
            "Cách giải quyết của chủ nhà chỉ trả lại 2 triệu là không đúng luật.",
            "Căn cứ khoản 2 Điều 328 BLDS 2015: bên nhận cọc từ chối giao kết hợp đồng phải trả lại tiền cọc và bồi thường một khoản tiền tương đương giá trị cọc.",
            "Chủ nhà phải trả cho Cường tổng cộng 4 triệu đồng (trừ khi có thỏa thuận khác)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng chế tài phạt cọc khi bên nhận đặt cọc từ chối giao kết theo Điều 328 BLDS."
        }
    },
    {
        "id": "TT_035",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Hợp đồng thuê phòng trọ thỏa thuận rõ giá thuê là 3 triệu đồng/tháng và tiền nước 100.000 đồng/người/tháng. Tuy nhiên, sau 2 tháng ở, chủ nhà tự đặt ra thêm một khoản phí mới là 'phí khấu hao tài sản nhà trọ' 200.000 đồng/tháng/phòng và yêu cầu người thuê phải nộp thêm vào kỳ trả tiền tới. Người thuê có nghĩa vụ phải đóng khoản phí này không?",
        "ground_truth_answer": "Người thuê hoàn toàn không có nghĩa vụ phải đóng khoản 'phí khấu hao tài sản nhà trọ' này. Theo Điều 473 Bộ luật Dân sự 2015 và Điều 170 Luật Nhà ở 2023, giá thuê và các chi phí dịch vụ do các bên tự do thỏa thuận và xác lập trong hợp đồng thuê. Khi hợp đồng đã có hiệu lực, người sử dụng lao động hoặc chủ nhà không được quyền tự ý đặt thêm bất kỳ khoản phí nào ngoài hợp đồng nếu không được sự đồng thuận của bên thuê. Về bản chất, chi phí khấu hao hao mòn tự nhiên của tài sản đã nằm trong giá thuê nhà và là nghĩa vụ của bên cho thuê theo Điều 477 BLDS 2015; việc chủ nhà tự ý thu thêm là hành vi thu phí trái thỏa thuận hợp đồng.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 473,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê tài sản do các bên thỏa thuận hoặc do người thứ ba xác định theo yêu cầu của các bên, trừ trường hợp luật có quy định khác."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 477,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng như đã thỏa thuận, phù hợp với mục đích thuê trong suốt thời gian thuê; phải sửa chữa những hư hỏng, khuyết tật của tài sản thuê..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 170,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê nhà ở do các bên thỏa thuận..."
            }
        ],
        "keywords": ["tự ý thu phí khấu hao", "không có trong hợp đồng", "phí ngoài hợp đồng", "Điều 473 BLDS 2015", "Điều 170 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art473",
            "housing_91_2015_qh13_art477",
            "housing_27_2023_qh15_art170"
        ],
        "expected_answer_points": [
            "Người thuê không có nghĩa vụ phải nộp khoản phí tự đặt ra này.",
            "Căn cứ Điều 473 BLDS 2015 và Điều 170 Luật Nhà ở: giá thuê và các khoản phí phải theo đúng thỏa thuận hợp đồng.",
            "Chi phí bảo trì, khấu hao tài sản thuộc trách nhiệm của chủ nhà theo Điều 477 BLDS."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống chủ nhà tự ý đặt thêm phụ phí ngoài hợp đồng thuê nhà đã ký kết."
        }
    },
    {
        "id": "TT_036",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Thành thuê một căn nhà riêng trong ngõ với mục đích ghi trong hợp đồng là 'để ở'. Tuy nhiên, anh Thành mang hàng tấn hóa chất dễ cháy nổ và bình gas công nghiệp về chứa kín nhà để sang chiết bán hàng, bị tổ dân phố và hàng xóm nhiều lần phản ánh vì nguy cơ cháy nổ cao. Chủ nhà phát hiện và yêu cầu chấm dứt hợp đồng ngay lập tức. Quyết định của chủ nhà có đúng luật không?",
        "ground_truth_answer": "Quyết định yêu cầu chấm dứt hợp đồng của chủ nhà là hoàn toàn đúng pháp luật. Căn cứ điểm b khoản 1 Điều 172 Luật Nhà ở 2023 và Điều 480 Bộ luật Dân sự 2015: Bên thuê có nghĩa vụ sử dụng nhà ở đúng mục đích đã thỏa thuận trong hợp đồng; hành vi sử dụng nhà ở 'không đúng mục đích thỏa thuận trong hợp đồng' là một trong các căn cứ để bên cho thuê có quyền đơn phương chấm dứt hợp đồng thuê nhà ở. Ngoài ra, việc tàng trữ hóa chất dễ cháy nổ trái phép trong khu dân cư vi phạm nghiêm trọng quy định về phòng cháy chữa cháy và an ninh trật tự (điểm đ khoản 1 Điều 172). Chủ nhà có quyền gửi văn bản thông báo chấm dứt hợp đồng và yêu cầu anh Thành di dời toàn bộ hàng hóa nguy hiểm để bàn giao lại nhà.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "b",
                "annex": None,
                "supporting_quote": "Sử dụng nhà ở không đúng mục đích đã thỏa thuận trong hợp đồng"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 480,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải sử dụng tài sản thuê theo đúng công dụng của tài sản và đúng mục đích đã thỏa thuận."
            }
        ],
        "keywords": ["chứa hóa chất cháy nổ", "sử dụng sai mục đích", "chấm dứt hợp đồng", "điểm b khoản 1 Điều 172 Luật Nhà ở 2023", "Điều 480 BLDS"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art172",
            "housing_91_2015_qh13_art480"
        ],
        "expected_answer_points": [
            "Khẳng định chủ nhà có toàn quyền đơn phương chấm dứt hợp đồng thuê.",
            "Căn cứ điểm b khoản 1 Điều 172 Luật Nhà ở 2023: bên thuê sử dụng nhà sai mục đích (chứa hóa chất thay vì để ở).",
            "Căn cứ Điều 480 BLDS 2015: vi phạm nghĩa vụ sử dụng tài sản đúng mục đích đã thỏa thuận."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bên thuê sử dụng sai mục đích gây nguy cơ cháy nổ bị chủ nhà đơn phương chấm dứt hợp đồng."
        }
    },
    {
        "id": "TT_037",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Một nhóm 4 sinh viên thuê chung một nhà trọ, ký hợp đồng thuê 1 năm và cả 4 bạn đều đã hoàn thành thủ tục đăng ký tạm trú hợp pháp tại công an xã. Nhóm sinh viên yêu cầu chủ nhà hỗ trợ làm thủ tục cấp định mức điện sinh hoạt theo Thông tư 25/2018/TT-BCT để được hưởng giá điện theo biểu giá bậc thang của 1 hộ gia đình. Chủ nhà từ chối và nói chỉ nhà riêng có sổ đỏ mới được cấp định mức điện. Ý kiến của chủ nhà có đúng không?",
        "ground_truth_answer": "Ý kiến của chủ nhà là hoàn toàn sai. Theo quy định tại khoản 4 Điều 1 Thông tư 25/2018/TT-BCT: 'Trường hợp người thuê nhà có hợp đồng thuê nhà từ 12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực tiếp ký hợp đồng mua bán điện hoặc đại diện người thuê nhà ký hợp đồng mua bán điện; Cứ 04 người được tính là một hộ sử dụng điện để áp dụng giá bán lẻ điện sinh hoạt'. Vì nhóm 4 sinh viên có đầy đủ hợp đồng thuê 1 năm (từ 12 tháng trở lên) và có giấy xác nhận đăng ký tạm trú hợp pháp, nhóm sinh viên đủ điều kiện 100% để được tính 01 định mức hộ gia đình theo biểu giá điện bậc thang 6 bậc. Chủ nhà có trách nhiệm kê khai với công ty điện lực để cấp định mức cho người thuê; nếu chủ nhà cố tình trốn tránh để thu giá điện cao hơn sẽ bị xử phạt theo quy định pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp người thuê nhà có hợp đồng thuê nhà từ 12 tháng trở lên và có đăng ký tạm trú thì chủ nhà trực tiếp ký hợp đồng mua bán điện hoặc đại diện người thuê nhà ký hợp đồng mua bán điện (có cam kết thanh toán tiền điện của chủ nhà); Cứ 04 người được tính là một hộ sử dụng điện để áp dụng giá bán lẻ điện sinh hoạt..."
            }
        ],
        "keywords": ["cấp định mức điện 4 người", "hợp đồng 1 năm", "đăng ký tạm trú", "Thông tư 25/2018/TT-BCT", "chủ nhà sai"],
        "relevant_chunk_ids": ["housing_25_2018_tt_bct_art1_c3_4"],
        "expected_answer_points": [
            "Khẳng định ý kiến của chủ nhà là hoàn toàn sai.",
            "Căn cứ khoản 4 Điều 1 Thông tư 25/2018/TT-BCT: người thuê nhà có hợp đồng từ 12 tháng và có đăng ký tạm trú cứ 4 người được tính 1 hộ định mức điện.",
            "Chủ nhà có nghĩa vụ kê khai với bên điện lực để cấp định mức theo biểu giá 6 bậc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng định mức điện sinh hoạt 4 người 1 hộ cho sinh viên thuê trọ dài hạn."
        }
    },
    {
        "id": "TT_038",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Anh Nam ký hợp đồng thuê nhà 1 năm và trả trước 6 tháng tiền nhà. Sau 1 tháng dọn vào ở, cơ quan thi hành án dân sự đến niêm phong kê biên căn nhà để thi hành bản án đòi nợ của chủ nhà và yêu cầu anh Nam phải dọn đồ rời đi ngay lập tức. Hóa ra căn nhà đã có quyết định kê biên trước thời điểm ký hợp đồng nhưng chủ nhà giấu. Anh Nam có quyền gì để bảo vệ lợi ích của mình?",
        "ground_truth_answer": "Anh Nam được pháp luật bảo vệ quyền lợi và có quyền hủy bỏ hợp đồng, đòi lại toàn bộ tiền thuê đã trả trước kèm bồi thường thiệt hại. Thứ nhất, theo Điều 160 Luật Nhà ở 2023, điều kiện của nhà ở tham gia giao dịch (kể cả cho thuê) là nhà ở 'không thuộc diện đang có tranh chấp, khiếu nại, khiếu kiện về quyền sở hữu' và 'không bị kê biên để thi hành án hoặc để chấp hành quyết định hành chính'. Việc chủ nhà đem căn nhà đã bị kê biên thi hành án cho thuê là giao dịch vi phạm điều cấm của luật, dẫn đến hợp đồng thuê nhà bị vô hiệu do lừa dối (Điều 127 BLDS 2015). Thứ hai, theo Điều 478 BLDS 2015, bên cho thuê vi phạm nghĩa vụ thông báo quyền của người thứ ba và nghĩa vụ bảo đảm quyền sử dụng tài sản ổn định. Anh Nam có quyền chấm dứt hợp đồng ngay lập tức, yêu cầu chủ nhà hoàn trả lại 5 tháng tiền nhà trả trước, hoàn trả tiền đặt cọc và bồi thường toàn bộ thiệt hại chi phí chuyển dọn nhà.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 160,
                "clause": 1,
                "point": "b",
                "annex": None,
                "supporting_quote": "Không thuộc diện đang có tranh chấp, khiếu nại, khiếu kiện về quyền sở hữu; đang trong thời hạn sở hữu nhà ở đối với trường hợp sở hữu nhà ở có thời hạn; Không bị kê biên để thi hành án hoặc để chấp hành quyết định hành chính đã có hiệu lực pháp luật của cơ quan nhà nước có thẩm quyền hoặc không thuộc diện bị áp dụng biện pháp khẩn cấp tạm thời, biện pháp ngăn chặn theo quyết định của Tòa án hoặc cơ quan nhà nước có thẩm quyền;"
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp có tranh chấp về quyền sở hữu đối với tài sản thuê mà bên thuê không được sử dụng tài sản ổn định thì bên thuê có quyền đơn phương chấm dứt thực hiện hợp đồng và yêu cầu bồi thường thiệt hại."
            }
        ],
        "keywords": ["nhà bị kê biên thi hành án", "hợp đồng vô hiệu", "Điều 160 Luật Nhà ở 2023", "Điều 478 BLDS 2015", "đòi lại tiền nhà trả trước"],
        "relevant_chunk_ids": [
            "housing_27_2023_qh15_art160",
            "housing_91_2015_qh13_art478"
        ],
        "expected_answer_points": [
            "Nhà ở bị kê biên thi hành án không đủ điều kiện cho thuê theo Điều 160 Luật Nhà ở 2023.",
            "Giao dịch vi phạm điều cấm và bên cho thuê vi phạm nghĩa vụ bảo đảm theo Điều 478 BLDS 2015.",
            "Anh Nam có quyền đơn phương chấm dứt hợp đồng, đòi lại toàn bộ tiền thuê đã trả trước và tiền cọc kèm bồi thường thiệt hại."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống nhà thuê vi phạm điều kiện giao dịch theo Điều 160 Luật Nhà ở (bị kê biên thi hành án)."
        }
    },
    {
        "id": "TT_039",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Hợp đồng thuê phòng trọ giữa chị Trang và ông Cường ghi: 'Tiền thuê nhà trả theo từng tháng', nhưng hai bên quên không ghi rõ cụ thể là phải nộp tiền vào ngày mùng mấy hàng tháng. Ngày mùng 1 đầu tháng, ông Cường đến đòi tiền nhà, chị Trang hẹn ngày mùng 10 (ngày nhận lương) sẽ chuyển khoản. Ông Cường không đồng ý, bảo chậm nộp tiền là vi phạm hợp đồng và đòi đuổi chị Trang. Quy định pháp luật giải quyết thời hạn thanh toán khi hợp đồng không ghi rõ ngày như thế nào?",
        "ground_truth_answer": "Ông Cường không có quyền đuổi chị Trang và hành vi của chị Trang không bị coi là vi phạm hợp đồng. Căn cứ khoản 2 Điều 481 Bộ luật Dân sự 2015 quy định về trả tiền thuê: 'Trường hợp các bên không thỏa thuận về thời hạn trả tiền thuê thì thời hạn trả tiền thuê được xác định theo tập quán nơi thực hiện hợp đồng; nếu không thể xác định được thời hạn theo tập quán thì bên thuê phải trả tiền khi trả lại tài sản thuê'. Đồng thời, theo điểm a khoản 1 Điều 172 Luật Nhà ở 2023, chủ nhà chỉ có quyền đơn phương chấm dứt hợp đồng khi bên thuê không trả tiền thuê từ 03 tháng trở lên mà không có lý do chính đáng. Việc chị Trang hẹn ngày mùng 10 trả tiền khi chưa xác định ngày cụ thể trong hợp đồng không cấu thành hành vi vi phạm pháp luật; ông Cường không có quyền lấy cớ này để đuổi chị Trang.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 481,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp các bên không thỏa thuận về thời hạn trả tiền thuê thì thời hạn trả tiền thuê được xác định theo tập quán nơi thực hiện hợp đồng; nếu không thể xác định được thời hạn theo tập quán thì bên thuê phải trả tiền khi trả lại tài sản thuê."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 1,
                "point": "a",
                "annex": None,
                "supporting_quote": "Không trả tiền thuê nhà ở theo thỏa thuận từ 03 tháng trở lên mà không có lý do chính đáng"
            }
        ],
        "keywords": ["thời hạn trả tiền thuê", "không thỏa thuận ngày trả", "tập quán", "khoản 2 Điều 481 BLDS 2015", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art481",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Hợp đồng không ghi ngày trả tiền cụ thể thì xác định theo tập quán theo khoản 2 Điều 481 BLDS 2015.",
            "Chị Trang hẹn ngày mùng 10 sau khi nhận lương là hợp lý và không vi phạm hợp đồng.",
            "Chủ nhà chỉ được đơn phương chấm dứt khi nợ tiền từ 03 tháng trở lên theo Điều 172 Luật Nhà ở 2023; không được đuổi khách."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống giải quyết tranh chấp thời điểm trả tiền thuê khi hợp đồng không ghi ngày cụ thể theo Điều 481 BLDS."
        }
    },
    {
        "id": "TT_040",
        "domain": "thue_tro",
        "question_type": "scenario",
        "question": "Hợp đồng thuê phòng trọ hết hạn, anh Hoàng chuyển đi nhưng cố tình giữ lại 2 chìa khóa cổng và cửa phòng, đồng thời để lại trong phòng một đống xà bần rác thải cồng kềnh (tủ rách, giường gãy) gây cản trở và khiến chủ nhà phải thuê thợ khóa và xe chở rác dọn dẹp hết 800.000 đồng. Chủ nhà có quyền khấu trừ 800.000 đồng này vào tiền đặt cọc của anh Hoàng không?",
        "ground_truth_answer": "Chủ nhà hoàn toàn có quyền khấu trừ 800.000 đồng vào tiền đặt cọc của anh Hoàng. Theo Điều 482 Bộ luật Dân sự 2015, bên thuê có nghĩa vụ: 'trả lại tài sản thuê trong tình trạng như khi nhận, trừ hao mòn tự nhiên... và phải giao lại toàn bộ giấy tờ, chìa khóa liên quan đến tài sản thuê'. Việc anh Hoàng không trả lại chìa khóa và bỏ lại rác thải cồng kềnh là hành vi vi phạm nghĩa vụ hoàn trả tài sản thuê, gây thiệt hại thực tế trực tiếp cho bên cho thuê. Căn cứ khoản 2 Điều 328 Bộ luật Dân sự 2015, tiền đặt cọc được dùng để bảo đảm thực hiện nghĩa vụ và trừ để thực hiện nghĩa vụ bồi thường thiệt hại; do đó chủ nhà có quyền khấu trừ 800.000 đồng chi phí dọn rác và thay ổ khóa thực tế, và hoàn trả phần tiền cọc còn lại cho anh Hoàng.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 482,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên thuê phải trả lại tài sản thuê trong tình trạng như khi nhận, trừ hao mòn tự nhiên hoặc theo đúng như tình trạng đã thỏa thuận; nếu giá trị của tài sản thuê bị giảm sút so với tình trạng khi nhận thì bên cho thuê có quyền yêu cầu bồi thường thiệt hại, trừ hao mòn tự nhiên."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền"
            }
        ],
        "keywords": ["trả phòng để lại rác", "không trả chìa khóa", "khấu trừ tiền cọc", "Điều 482 BLDS 2015", "Điều 328"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art482",
            "housing_91_2015_qh13_art328"
        ],
        "expected_answer_points": [
            "Chủ nhà có toàn quyền khấu trừ 800.000 đồng chi phí thực tế vào tiền đặt cọc.",
            "Căn cứ Điều 482 BLDS 2015: người thuê có nghĩa vụ trả lại nhà đúng tình trạng ban đầu và bàn giao chìa khóa.",
            "Chi phí dọn dẹp và thay khóa là thiệt hại thực tế do lỗi của bên thuê theo Điều 328 và 482."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bên thuê vi phạm nghĩa vụ bàn giao nhà thuê và xử lý khấu trừ tiền đặt cọc."
        }
    },

    # =========================================================================
    # NEGATIVE QUESTIONS (TT_041 - TT_050)
    # =========================================================================
    {
        "id": "TT_041",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Trình tự, thủ tục thẩm duyệt thiết kế phòng cháy chữa cháy đối với tổ hợp kho xăng dầu đầu mối cấp 1 có sức chứa trên 50.000 m3 được quy định tại những văn bản nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của cơ sở dữ liệu hiện tại. Hệ thống chỉ chứa văn bản pháp luật về nhà ở, hợp đồng thuê nhà dân sự và biểu giá bán lẻ điện sinh hoạt, không thu thập Luật Phòng cháy và chữa cháy, Nghị định 136/2020/NĐ-CP hoặc các quy chuẩn kỹ thuật quốc gia về an toàn kho xăng dầu công nghiệp.",
        "ground_truth_articles": [],
        "keywords": ["PCCC kho xăng dầu", "thẩm duyệt PCCC", "kho xăng dầu cấp 1", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc quy định về an toàn kỹ thuật kho xăng dầu công nghiệp, ngoài phạm vi corpus.",
            "Từ chối đưa ra kết luận chi tiết do không có dữ liệu."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Thủ tục thẩm duyệt PCCC kho xăng dầu đầu mối (ngoài 3 domains hẹp)."
        }
    },
    {
        "id": "TT_042",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Quy trình kê khai và hồ sơ miễn giảm thuế thu nhập cá nhân khi chuyển nhượng quyền sử dụng đất nông nghiệp vượt hạn mức tại Việt Nam được thực hiện như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi của hệ thống. Cơ sở dữ liệu pháp luật hiện có chỉ bao gồm các quy định về hợp đồng thuê nhà ở và giá điện sinh hoạt, không bao gồm Luật Đất đai, Luật Thuế thu nhập cá nhân và các thông tư hướng dẫn quản lý thuế chuyển nhượng bất động sản nông nghiệp.",
        "ground_truth_articles": [],
        "keywords": ["thuế chuyển nhượng đất", "đất nông nghiệp", "thuế thu nhập cá nhân", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc pháp luật đất đai và thuế thu nhập cá nhân, ngoài phạm vi corpus.",
            "Từ chối tư vấn nội dung ngoài cơ sở dữ liệu."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Thuế chuyển nhượng đất nông nghiệp."
        }
    },
    {
        "id": "TT_043",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Điều kiện và mức thuế trước bạ bổ sung (Additional Buyer's Stamp Duty - ABSD) để cá nhân người nước ngoài mua và sở hữu căn hộ chung cư tư nhân tại Singapore là bao nhiêu phần trăm?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của hệ thống. Hệ thống chỉ quản lý và tư vấn pháp luật nhà ở của Việt Nam, không chứa các quy định pháp luật về nhà ở, di trú và chính sách thuế bất động sản ABSD của Singapore.",
        "ground_truth_articles": [],
        "keywords": ["mua nhà Singapore", "thuế ABSD", "người nước ngoài mua chung cư", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Tuyên bố câu hỏi thuộc pháp luật bất động sản và thuế của Singapore, ngoài phạm vi corpus.",
            "Từ chối cung cấp thông tin pháp luật nước ngoài."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Luật bất động sản và thuế ABSD của Singapore."
        }
    },
    {
        "id": "TT_044",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Thủ tục và hồ sơ xin cấp giấy phép xây dựng mới nhà ở riêng lẻ đô thị loại I có tầng hầm theo quy định của Luật Xây dựng Việt Nam gồm những bản vẽ gì?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi dữ liệu của hệ thống. Cơ sở dữ liệu tập trung vào hợp đồng thuê nhà ở và quyền lợi người thuê trọ theo Luật Nhà ở 2023 và Bộ luật Dân sự 2015, không chứa các điều khoản về thủ tục cấp phép xây dựng công trình thuộc Luật Xây dựng và các Nghị định quản lý dự án đầu tư xây dựng.",
        "ground_truth_articles": [],
        "keywords": ["giấy phép xây dựng", "nhà có tầng hầm", "Luật Xây dựng", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc Luật Xây dựng về cấp giấy phép xây dựng, ngoài phạm vi corpus thuê nhà.",
            "Nêu rõ giới hạn cơ sở dữ liệu."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Cấp phép xây dựng theo Luật Xây dựng."
        }
    },
    {
        "id": "TT_045",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Quy định bắt buộc về phân loại chất thải rắn sinh hoạt tại nguồn và mức phạt tiền vi phạm tại thành phố Đà Nẵng theo đề án quản lý rác thải địa phương là bao nhiêu?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi thu thập của cơ sở dữ liệu. Vấn đề phân loại rác thải tại nguồn được điều chỉnh bởi Luật Bảo vệ môi trường 2020 và các quyết định, quy chế riêng của UBND TP. Đà Nẵng, không thuộc phạm vi của 3 lĩnh vực hẹp trong corpus hiện tại.",
        "ground_truth_articles": [],
        "keywords": ["phân loại rác thải tại nguồn", "Đà Nẵng", "Luật Bảo vệ môi trường", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc pháp luật bảo vệ môi trường và đề án địa phương, ngoài phạm vi dữ liệu.",
            "Từ chối đưa ra kết luận mức phạt."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Phân loại rác thải theo quy chế địa phương TP. Đà Nẵng."
        }
    },
    {
        "id": "TT_046",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Chủ nhà trọ vừa gửi thông báo tháng sau sẽ tăng tiền thuê phòng thêm 300.000 đồng/tháng thì tôi có thể khởi kiện chủ nhà ra Tòa án được không?",
        "ground_truth_answer": "Không đủ thông tin để kết luận chắc chắn bạn có thể khởi kiện thành công hay không. Căn cứ Điều 473 Bộ luật Dân sự 2015 và Điều 170, 172 Luật Nhà ở 2023, việc chủ nhà tăng giá thuê có hợp pháp hay không phụ thuộc chặt chẽ vào các dữ kiện: 1) Hợp đồng thuê nhà giữa hai bên có thời hạn hay không xác định thời hạn; 2) Thời hạn hợp đồng hiện tại còn hiệu lực hay đã hết hạn; 3) Trong hợp đồng có điều khoản cho phép chủ nhà điều chỉnh giá thuê theo chu kỳ (ví dụ sau 6 tháng hoặc 1 năm) hay không. Nếu hợp đồng đang còn hạn và cam kết giữ nguyên giá thì việc chủ nhà tự ý tăng giá là vi phạm hợp đồng; ngược lại nếu hợp đồng đã hết hạn hoặc có điều khoản cho phép tăng giá thì hành vi của chủ nhà là hợp lệ. Do chưa rõ các điều khoản trong hợp đồng, chưa thể đưa ra câu trả lời dứt khoát.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 473,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Giá thuê tài sản do các bên thỏa thuận hoặc do người thứ ba xác định theo yêu cầu của các bên..."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "Tăng giá thuê nhà ở bất hợp lý hoặc tăng giá thuê mà không thông báo trước cho bên thuê theo thỏa thuận"
            }
        ],
        "keywords": ["tăng tiền thuê 300k", "khởi kiện chủ nhà", "thiếu dữ kiện", "thời hạn hợp đồng", "Điều 473 BLDS 2015", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art473",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để khẳng định việc tăng giá là đúng hay sai.",
            "Căn cứ Điều 473 BLDS và Điều 172 Luật Nhà ở: cần kiểm tra điều khoản điều chỉnh giá trong hợp đồng và thời hạn còn lại của hợp đồng.",
            "Nếu hợp đồng không cho phép tăng giá thì chủ nhà vi phạm; nếu hợp đồng đã hết hạn thì chủ nhà có quyền thỏa thuận giá mới."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần kiểm tra nội dung hợp đồng và thời hạn thuê để xác định tính hợp pháp của việc tăng giá."
        }
    },
    {
        "id": "TT_047",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Tôi thuê phòng trọ chuyển đi đột ngột thì chủ nhà có được quyền giữ lại toàn bộ 3 triệu đồng tiền cọc của tôi không?",
        "ground_truth_answer": "Không đủ dữ kiện để khẳng định chủ nhà có được giữ cọc hay không. Căn cứ khoản 2 Điều 328 Bộ luật Dân sự 2015 và khoản 3 Điều 172 Luật Nhà ở 2023: Việc bên thuê chuyển đi đột ngột (không báo trước đủ 30 ngày) có bị mất toàn bộ tiền cọc hay không phụ thuộc hoàn toàn vào: 1) Hợp đồng thuê nhà có quy định điều khoản phạt cọc nếu chấm dứt trước thời hạn hay không; 2) Lý do chuyển đi đột ngột là gì (nếu do phòng trọ bị hư hỏng nặng có nguy cơ sụp đổ hoặc chủ nhà có hành vi vi phạm nghiêm trọng thì bên thuê được quyền đơn phương chấm dứt không mất cọc theo khoản 2 Điều 172); 3) Bạn có còn nợ tiền nhà, tiền điện nước hay làm hư hỏng thiết bị phòng trọ cần khấu trừ cọc hay không. Do thiếu các dữ kiện này nên chưa thể kết luận dứt khoát.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 328,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc... trừ trường hợp có thỏa thuận khác."
            },
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản... biết trước ít nhất 30 ngày..."
            }
        ],
        "keywords": ["chuyển đi đột ngột", "giữ 3 triệu tiền cọc", "thiếu dữ kiện", "Điều 328 BLDS", "Điều 172 Luật Nhà ở 2023"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art328",
            "housing_27_2023_qh15_art172"
        ],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để kết luận chủ nhà được hay không được giữ cọc.",
            "Căn cứ Điều 328 BLDS và Điều 172 Luật Nhà ở: phụ thuộc điều khoản thỏa thuận trong hợp đồng về phạt cọc và nguyên nhân chuyển đi.",
            "Cần làm rõ bạn có nợ tiền nhà/điện nước hay phòng trọ có hư hỏng cần cấn trừ cọc hay không."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần làm rõ thỏa thuận xử lý cọc trong hợp đồng và lý do chuyển đi đột ngột."
        }
    },
    {
        "id": "TT_048",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Tôi để xe máy ở sân khu trọ bị kẻ gian đột nhập bẻ khóa trộm mất thì chủ nhà trọ có trách nhiệm phải đền tiền xe máy cho tôi không?",
        "ground_truth_answer": "Không đủ dữ kiện để khẳng định chủ nhà trọ có trách nhiệm bồi thường chiếc xe máy hay không. Theo quy định của Bộ luật Dân sự 2015 về hợp đồng thuê tài sản và hợp đồng gửi giữ tài sản (Điều 554, 556): Hợp đồng thuê phòng trọ thông thường chỉ chuyển giao quyền sử dụng diện tích phòng ở, không mặc nhiên bao hàm nghĩa vụ trông giữ và bảo quản tài sản cá nhân như xe máy. Để xác định chủ nhà có trách nhiệm bồi thường hay không, cần có các dữ kiện: 1) Giữa bạn và chủ nhà có thỏa thuận riêng về việc gửi giữ xe máy (có vé xe, có nội quy ghi rõ chủ nhà chịu trách nhiệm an ninh tài sản ở sân) hoặc có thu tiền phí gửi xe hàng tháng hay không; 2) Khu trọ có người bảo vệ trông giữ riêng hay chỉ là sân để xe tự quản do người thuê tự khóa cổng. Nếu có hợp đồng/quan hệ gửi giữ tài sản thì bên giữ phải bồi thường; nếu là sân chung tự quản thì người thuê tự chịu rủi ro mất mát.",
        "ground_truth_articles": [
            {
                "law_id": "91/2015/QH13",
                "article_number": 472,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng thuê tài sản là sự thỏa thuận giữa các bên, theo đó bên cho thuê giao tài sản cho bên thuê để sử dụng trong một thời hạn, bên thuê phải trả tiền thuê."
            },
            {
                "law_id": "91/2015/QH13",
                "article_number": 478,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên cho thuê phải bảo đảm quyền sử dụng tài sản ổn định cho bên thuê."
            }
        ],
        "keywords": ["mất xe máy ở phòng trọ", "chủ nhà đền xe không", "thiếu dữ kiện", "hợp đồng gửi giữ tài sản", "sân xe tự quản"],
        "relevant_chunk_ids": [
            "housing_91_2015_qh13_art472",
            "housing_91_2015_qh13_art478"
        ],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để kết luận chủ nhà có phải bồi thường xe máy hay không.",
            "Cần xác định có quan hệ gửi giữ tài sản (thu phí giữ xe, phát vé xe, cam kết trông xe) hay sân tự quản.",
            "Nếu có thu phí gửi xe thì chủ nhà phải bồi thường theo hợp đồng gửi giữ; nếu là sân tự quản thì chủ nhà không có nghĩa vụ bồi thường."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần làm rõ thỏa thuận trông giữ xe máy riêng biệt giữa chủ nhà và người thuê."
        }
    },
    {
        "id": "TT_049",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Hóa đơn tiền điện tháng này của tôi tại phòng trọ là 800.000 đồng thì chủ nhà tính giá như vậy có bị đắt quá và vi phạm pháp luật không?",
        "ground_truth_answer": "Không đủ dữ kiện để kết luận số tiền 800.000 đồng tiền điện là đắt hay có vi phạm pháp luật hay không. Căn cứ Thông tư 25/2018/TT-BCT và Quyết định 2699/QĐ-BCT, để xác định việc tính tiền điện có đúng luật hay không, cần có các thông tin thiết yếu sau: 1) Tổng sản lượng điện tiêu thụ trong tháng đo đếm được tại công tơ là bao nhiêu kWh; 2) Đơn giá điện mà chủ nhà đang áp dụng là bao nhiêu đồng/kWh; 3) Hình thức tính giá điện của phòng trọ đang áp dụng là theo biểu giá 6 bậc thang (nếu có đăng ký tạm trú và hợp đồng dài hạn) hay áp dụng giá bán lẻ bậc 3 (2.271 đồng/kWh chưa VAT). Nếu bạn dùng nhiều thiết bị công suất lớn (máy lạnh, bình nóng lạnh, bếp từ) tiêu thụ 300 - 400 kWh thì số tiền 800.000 đồng có thể là hoàn toàn đúng giá nhà nước. Do thiếu chỉ số công tơ và đơn giá cụ thể, chưa thể đưa ra kết luận.",
        "ground_truth_articles": [
            {
                "law_id": "25/2018/TT-BCT",
                "article_number": 1,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Chủ nhà trọ có trách nhiệm thu tiền điện của người thuê nhà theo đúng giá bán lẻ điện trong hoá đơn tiền điện hàng tháng..."
            },
            {
                "law_id": "2699/QĐ-BCT",
                "article_number": 1,
                "clause": None,
                "point": None,
                "annex": "Biểu giá bán lẻ điện",
                "supporting_quote": "Biểu giá bán lẻ điện sinh hoạt 6 bậc thang"
            }
        ],
        "keywords": ["tiền điện 800k", "tính tiền điện đắt không", "thiếu dữ kiện", "chỉ số công tơ kWh", "Thông tư 25/2018", "Quyết định 2699/QĐ-BCT"],
        "relevant_chunk_ids": [
            "housing_25_2018_tt_bct_art1_c3_4",
            "housing_2699_q_bct_art1"
        ],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để khẳng định 800.000 đồng tiền điện là đắt hay đúng luật.",
            "Cần biết số lượng điện tiêu thụ thực tế (chỉ số kWh trên công tơ) và đơn giá chủ nhà tính mỗi kWh.",
            "Căn cứ Thông tư 25/2018/TT-BCT và Quyết định 2699/QĐ-BCT: đối chiếu đơn giá với biểu giá bậc 3 hoặc bậc thang."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần có sản lượng tiêu thụ kWh trên công tơ và đơn giá tính điện cụ thể."
        }
    },
    {
        "id": "TT_050",
        "domain": "thue_tro",
        "question_type": "negative",
        "question": "Theo Luật Nhà ở 2023, người thuê phòng trọ muốn chuyển đi chỉ cần nhắn tin báo trước cho chủ nhà 24 giờ là được coi là chấm dứt hợp đồng hợp pháp đúng không?",
        "ground_truth_answer": "Khẳng định trong câu hỏi là tiền đề sai. Căn cứ khoản 3 Điều 172 Luật Nhà ở 2023 quy định về đơn phương chấm dứt hợp đồng thuê nhà ở: 'Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày, trừ trường hợp các bên có thỏa thuận khác'. Pháp luật không cho phép người thuê nhà chỉ báo trước 24 giờ mà bắt buộc thời hạn báo trước tối thiểu theo luật định là 30 ngày. Việc chỉ báo trước 24 giờ mà chuyển đi bị coi là đơn phương chấm dứt hợp đồng trái pháp luật và nếu gây thiệt hại thì bên thuê phải bồi thường thiệt hại theo quy định.",
        "ground_truth_articles": [
            {
                "law_id": "27/2023/QH15",
                "article_number": 172,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Bên đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở phải thông báo bằng văn bản hoặc bằng hình thức khác theo thỏa thuận cho bên kia biết trước ít nhất 30 ngày, trừ trường hợp các bên có thỏa thuận khác; trường hợp vi phạm quy định tại khoản này mà gây thiệt hại thì phải bồi thường theo quy định của pháp luật."
            }
        ],
        "keywords": ["báo trước 24 giờ", "tiền đề sai", "báo trước ít nhất 30 ngày", "khoản 3 Điều 172 Luật Nhà ở 2023", "chấm dứt trái luật"],
        "relevant_chunk_ids": ["housing_27_2023_qh15_art172"],
        "expected_answer_points": [
            "Bác bỏ tiền đề sai: luật không quy định thời hạn báo trước 24 giờ.",
            "Căn cứ khoản 3 Điều 172 Luật Nhà ở 2023: thời hạn báo trước luật định là ít nhất 30 ngày (trừ khi có thỏa thuận khác).",
            "Báo trước 24 giờ là vi phạm thời hạn báo trước và có thể phải bồi thường thiệt hại nếu phát sinh."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative tiền đề sai / insufficient_info: Câu hỏi đưa ra tiền đề sai về thời hạn báo trước 24 giờ."
        }
    }
]
