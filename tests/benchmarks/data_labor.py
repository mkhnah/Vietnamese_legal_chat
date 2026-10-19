"""
Labor domain benchmark questions (50 questions: LD_001 to LD_050).
Distribution:
- 20 Direct (LD_001 to LD_020)
- 20 Scenario (LD_021 to LD_040)
- 10 Negative (LD_041 to LD_050): 5 out_of_scope, 5 insufficient_info
All ground-truth citations and chunk IDs are verified against legal_chunks.jsonl and law_metadata.json.
"""

LABOR_QUESTIONS = [
    # =========================================================================
    # DIRECT QUESTIONS (LD_001 - LD_020)
    # =========================================================================
    {
        "id": "LD_001",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Sinh viên làm thêm part-time có bắt buộc phải ký hợp đồng lao động bằng văn bản không?",
        "ground_truth_answer": "Theo quy định tại Điều 14 và Điều 32 Bộ luật Lao động 2019, người làm việc part-time (làm việc không trọn thời gian) khi xác lập quan hệ lao động phải giao kết hợp đồng lao động. Về hình thức, hợp đồng lao động phải được giao kết bằng văn bản hoặc phương tiện điện tử dưới hình thức thông điệp dữ liệu (khoản 1 Điều 14). Hai bên chỉ có thể giao kết bằng lời nói đối với hợp đồng có thời hạn dưới 01 tháng (khoản 2 Điều 14), trừ trường hợp người chưa đủ 15 tuổi làm việc bắt buộc phải ký bằng văn bản (điểm a khoản 1 Điều 145).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 14,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng lao động phải được giao kết bằng văn bản và được làm thành 02 bản, người lao động giữ 01 bản, người sử dụng lao động giữ 01 bản, trừ trường hợp quy định tại khoản 2 Điều này."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 14,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Hai bên có thể giao kết hợp đồng lao động bằng lời nói đối với hợp đồng có thời hạn dưới 01 tháng..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 32,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động thỏa thuận với người sử dụng lao động làm việc không trọn thời gian khi giao kết hợp đồng lao động."
            }
        ],
        "keywords": ["hợp đồng lao động", "part-time", "làm thêm", "văn bản", "Điều 14", "Điều 32"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art14", "labor_45_2019_qh14_art32"],
        "expected_answer_points": [
            "Hợp đồng lao động phải giao kết bằng văn bản hoặc thông điệp dữ liệu điện tử theo khoản 1 Điều 14.",
            "Làm việc part-time là làm việc không trọn thời gian theo Điều 32, vẫn áp dụng đầy đủ quy chuẩn hợp đồng lao động.",
            "Cho phép giao kết bằng lời nói nếu hợp đồng có thời hạn dưới 01 tháng theo khoản 2 Điều 14."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Hỏi trực tiếp về hình thức HĐLĐ cho sinh viên làm việc không trọn thời gian."
        }
    },
    {
        "id": "LD_002",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Quy định về thời gian thử việc tối đa và mức tiền lương trong thời gian thử việc theo Bộ luật Lao động 2019 như thế nào?",
        "ground_truth_answer": "Theo Điều 25 và Điều 26 Bộ luật Lao động 2019, thời gian thử việc do hai bên thỏa thuận nhưng chỉ được thử việc 01 lần đối với một công việc và bảo đảm: không quá 180 ngày đối với công việc của người quản lý doanh nghiệp; không quá 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ từ cao đẳng trở lên; không quá 30 ngày đối với công việc cần trình độ trung cấp, công nhân kỹ thuật; và không quá 06 ngày làm việc đối với công việc khác. Không áp dụng thử việc đối với HĐLĐ có thời hạn dưới 01 tháng (khoản 3 Điều 24). Về tiền lương thử việc, do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó (Điều 26).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 25,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời gian thử việc do hai bên thỏa thuận căn cứ vào tính chất và mức độ phức tạp của công việc nhưng chỉ được thử việc một lần đối với một công việc và bảo đảm điều kiện sau đây: 1. Không quá 180 ngày đối với công việc của người quản lý doanh nghiệp... 2. Không quá 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 26,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó."
            }
        ],
        "keywords": ["thời gian thử việc", "tiền lương thử việc", "85% mức lương", "Điều 25", "Điều 26"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art24", "labor_45_2019_qh14_art25", "labor_45_2019_qh14_art26"],
        "expected_answer_points": [
            "Thời gian thử việc tối đa: 180 ngày (quản lý), 60 ngày (trình độ cao đẳng trở lên), 30 ngày (trung cấp), 06 ngày (công việc khác).",
            "Nguyên tắc chỉ được thử việc một lần đối với một công việc.",
            "Tiền lương thử việc ít nhất bằng 85% mức lương của công việc đó theo Điều 26."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Hỏi trực tiếp về khung thời gian thử việc theo từng trình độ và tỷ lệ lương tối thiểu 85%."
        }
    },
    {
        "id": "LD_003",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Hợp đồng lao động bắt buộc phải bao gồm những nội dung chủ yếu nào theo quy định pháp luật?",
        "ground_truth_answer": "Theo khoản 1 Điều 21 Bộ luật Lao động 2019, hợp đồng lao động phải có các nội dung chủ yếu sau: a) Tên, địa chỉ của người sử dụng lao động và họ tên, chức danh của người giao kết; b) Họ tên, ngày tháng năm sinh, giới tính, nơi cư trú, số thẻ CCCD/hộ chiếu của người lao động; c) Công việc và địa điểm làm việc; d) Thời hạn của hợp đồng lao động; đ) Mức lương theo công việc hoặc chức danh, hình thức trả lương, kỳ hạn trả lương, phụ cấp lương và các khoản bổ sung khác; e) Chế độ nâng bậc, nâng lương; g) Thời giờ làm việc, thời giờ nghỉ ngơi; h) Trang bị bảo hộ lao động; i) Bảo hiểm xã hội, BHYT, BHTN; k) Đào tạo, bồi dưỡng, nâng cao trình độ kỹ năng nghề.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 21,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Hợp đồng lao động phải có những nội dung chủ yếu sau đây: a) Tên, địa chỉ của người sử dụng lao động... b) Họ tên, ngày tháng năm sinh... c) Công việc và địa điểm làm việc... đ) Mức lương theo công việc..."
            }
        ],
        "keywords": ["nội dung hợp đồng lao động", "Điều 21", "nội dung chủ yếu", "mức lương", "thời hạn hợp đồng"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art21"],
        "expected_answer_points": [
            "Liệt kê các nội dung bắt buộc: thông tin hai bên, công việc, địa điểm, thời hạn.",
            "Nội dung về tiền lương, hình thức trả lương, phụ cấp.",
            "Nội dung về thời giờ làm việc, thời giờ nghỉ ngơi, trang bị bảo hộ lao động và BHXH, BHYT, BHTN."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp nội dung chủ yếu của HĐLĐ theo Điều 21."
        }
    },
    {
        "id": "LD_004",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người sử dụng lao động có được quyền giữ bản chính văn bằng, chứng chỉ hoặc giấy tờ tùy thân của người lao động khi giao kết hợp đồng không?",
        "ground_truth_answer": "Không. Theo khoản 1 Điều 17 Bộ luật Lao động 2019, một trong những hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động là giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động. Hành vi này là vi phạm pháp luật và bị xử phạt vi phạm hành chính từ 20.000.000 đồng đến 25.000.000 đồng theo điểm a khoản 2 Điều 9 Nghị định 12/2022/NĐ-CP, đồng thời buộc phải hoàn trả lại bản chính cho người lao động.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 17,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 9,
                "clause": 2,
                "point": "a",
                "annex": None,
                "supporting_quote": "Phạt tiền từ 20.000.000 đồng đến 25.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây: a) Giữ bản chính giấy tờ tùy thân, văn bằng hoặc chứng chỉ của người lao động khi giao kết hoặc thực hiện hợp đồng lao động"
            }
        ],
        "keywords": ["giữ bằng gốc", "giấy tờ tùy thân", "văn bằng chứng chỉ", "Điều 17", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art17", "labor_12_2022_n_cp_art9_c1_2"],
        "expected_answer_points": [
            "Khẳng định rõ NSDLĐ hoàn toàn không có quyền giữ bản chính giấy tờ tùy thân hoặc văn bằng chứng chỉ theo khoản 1 Điều 17.",
            "Nêu chế tài xử phạt hành chính từ 20 - 25 triệu đồng theo Nghị định 12/2022/NĐ-CP.",
            "Buộc phải hoàn trả lại bản chính cho người lao động."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp hành vi bị cấm theo Điều 17 BLLĐ và chế tài xử phạt theo Nghị định 12."
        }
    },
    {
        "id": "LD_005",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Mức lương tối thiểu vùng theo tháng và theo giờ hiện hành áp dụng từ ngày 01/07/2024 tại 4 vùng kinh tế là bao nhiêu?",
        "ground_truth_answer": "Theo khoản 1 Điều 3 Nghị định 74/2024/NĐ-CP có hiệu lực từ ngày 01/07/2024 (thay thế Nghị định 38/2022/NĐ-CP), mức lương tối thiểu áp dụng đối với người lao động làm việc theo hợp đồng lao động tại 4 vùng như sau: Vùng I: 4.960.000 đồng/tháng (23.800 đồng/giờ); Vùng II: 4.410.000 đồng/tháng (21.200 đồng/giờ); Vùng III: 3.860.000 đồng/tháng (18.600 đồng/giờ); Vùng IV: 3.450.000 đồng/tháng (16.600 đồng/giờ).",
        "ground_truth_articles": [
            {
                "law_id": "74/2024/NĐ-CP",
                "article_number": 3,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ đối với người lao động làm việc cho người sử dụng lao động theo vùng như sau: Vùng I: Mức lương tối thiểu tháng 4.960.000 đồng, mức lương tối thiểu giờ 23.800 đồng... Vùng II: 4.410.000 đồng/tháng, 21.200 đồng/giờ... Vùng III: 3.860.000 đồng/tháng, 18.600 đồng/giờ... Vùng IV: 3.450.000 đồng/tháng, 16.600 đồng/giờ."
            }
        ],
        "keywords": ["lương tối thiểu vùng", "Nghị định 74/2024", "Vùng I", "4.960.000", "01/07/2024"],
        "relevant_chunk_ids": ["labor_74_2024_n_cp_art3"],
        "expected_answer_points": [
            "Căn cứ Nghị định 74/2024/NĐ-CP có hiệu lực từ 01/07/2024.",
            "Nêu đủ mức lương tối thiểu tháng cho cả 4 vùng: Vùng I: 4.960.000đ; Vùng II: 4.410.000đ; Vùng III: 3.860.000đ; Vùng IV: 3.450.000đ.",
            "Nêu mức lương tối thiểu giờ tương ứng: 23.800đ, 21.200đ, 18.600đ, 16.600đ/giờ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu mức lương tối thiểu vùng hiện hành theo Nghị định 74/2024/NĐ-CP."
        }
    },
    {
        "id": "LD_006",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Pháp luật quy định thời giờ làm việc bình thường của người lao động trong một ngày và trong một tuần tối đa là bao nhiêu giờ?",
        "ground_truth_answer": "Theo Điều 105 Bộ luật Lao động 2019, thời giờ làm việc bình thường không quá 08 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần. Người sử dụng lao động có quyền quy định thời giờ làm việc theo ngày hoặc theo tuần nhưng phải thông báo cho người lao động biết; trường hợp theo tuần thì thời giờ làm việc bình thường không quá 10 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần. Nhà nước khuyến khích người sử dụng lao động thực hiện tuần làm việc 40 giờ đối với người lao động.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 105,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời giờ làm việc bình thường không quá 08 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 105,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động có quyền quy định thời giờ làm việc theo ngày hoặc theo tuần nhưng phải thông báo cho người lao động biết; trường hợp theo tuần thì thời giờ làm việc bình thường không quá 10 giờ trong 01 ngày và không quá 48 giờ trong 01 tuần."
            }
        ],
        "keywords": ["thời giờ làm việc bình thường", "Điều 105", "8 giờ một ngày", "48 giờ một tuần"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art105"],
        "expected_answer_points": [
            "Thời giờ làm việc bình thường tối đa 08 giờ/ngày và 48 giờ/tuần theo khoản 1 Điều 105.",
            "Nếu làm việc theo tuần thì tối đa không quá 10 giờ/ngày và 48 giờ/tuần.",
            "Khuyến khích tuần làm việc 40 giờ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp thời giờ làm việc chuẩn theo Điều 105 BLLĐ."
        }
    },
    {
        "id": "LD_007",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người sử dụng lao động được tổ chức làm thêm giờ khi đáp ứng những điều kiện nào và giới hạn số giờ làm thêm tối đa là bao nhiêu?",
        "ground_truth_answer": "Theo Điều 107 Bộ luật Lao động 2019, người sử dụng lao động được sử dụng người lao động làm thêm giờ khi đáp ứng các điều kiện: 1) Phải được sự đồng ý của người lao động; 2) Bảo đảm số giờ làm thêm không quá 50% số giờ làm việc bình thường trong 01 ngày; trường hợp áp dụng thời giờ làm việc theo tuần thì tổng số giờ làm việc bình thường và làm thêm không quá 12 giờ trong 01 ngày; không quá 40 giờ trong 01 tháng; 3) Bảo đảm số giờ làm thêm không quá 200 giờ trong 01 năm, trừ một số ngành nghề, công việc đặc thù được làm thêm không quá 300 giờ trong 01 năm (khoản 3 Điều 107).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 107,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động được sử dụng người lao động làm thêm giờ khi đáp ứng đầy đủ các điều kiện sau đây: a) Phải được sự đồng ý của người lao động; b) Bảo đảm số giờ làm thêm của người lao động không quá 50% số giờ làm việc bình thường trong 01 ngày... không quá 40 giờ trong 01 tháng; c) Bảo đảm số giờ làm thêm của người lao động không quá 200 giờ trong 01 năm, trừ trường hợp quy định tại khoản 3 Điều này."
            }
        ],
        "keywords": ["làm thêm giờ", "Điều 107", "40 giờ một tháng", "200 giờ một năm", "sự đồng ý của người lao động"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art107"],
        "expected_answer_points": [
            "Bắt buộc phải có sự đồng ý của người lao động.",
            "Giới hạn: không quá 50% số giờ bình thường/ngày, không quá 40 giờ/tháng.",
            "Giới hạn năm: không quá 200 giờ/năm, trường hợp đặc biệt tối đa 300 giờ/năm."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các điều kiện và trần giờ làm thêm theo Điều 107 BLLĐ."
        }
    },
    {
        "id": "LD_008",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Tiền lương làm thêm giờ vào ngày thường, ngày nghỉ hằng tuần và ngày nghỉ lễ, Tết được tính theo mức tỷ lệ phần trăm như thế nào?",
        "ground_truth_answer": "Theo Điều 98 Bộ luật Lao động 2019, người lao động làm thêm giờ được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực trả theo công việc đang làm như sau: a) Vào ngày thường, ít nhất bằng 150%; b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%; c) Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít nhất bằng 300% (chưa kể tiền lương ngày lễ, tết, ngày nghỉ có hưởng lương đối với người lao động hưởng lương ngày). Trường hợp làm thêm giờ vào ban đêm thì ngoài khoản lương làm thêm giờ và phụ cấp làm việc ban đêm (ít nhất 30%), người lao động còn được trả thêm 20% tiền lương tính theo đơn giá tiền lương hoặc tiền lương của công việc làm vào ban ngày của ngày làm việc đó.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 98,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động làm thêm giờ được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực trả theo công việc đang làm như sau: a) Vào ngày thường, ít nhất bằng 150%; b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%; c) Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít nhất bằng 300% chưa kể tiền lương ngày lễ, tết, ngày nghỉ có hưởng lương đối với người lao động hưởng lương ngày."
            }
        ],
        "keywords": ["lương làm thêm giờ", "ngày thường 150%", "nghỉ hằng tuần 200%", "lễ tết 300%", "Điều 98"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art98"],
        "expected_answer_points": [
            "Ngày thường: ít nhất 150% tiền lương.",
            "Ngày nghỉ hằng tuần: ít nhất 200% tiền lương.",
            "Ngày nghỉ lễ, tết: ít nhất 300% tiền lương (chưa tính lương ngày nghỉ có hưởng lương)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu tỷ lệ phần trăm tính tiền lương làm thêm giờ theo Điều 98."
        }
    },
    {
        "id": "LD_009",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người lao động làm việc trong điều kiện bình thường được hưởng bao nhiêu ngày nghỉ phép hằng năm và thâm niên được cộng thêm ngày phép như thế nào?",
        "ground_truth_answer": "Theo khoản 1 Điều 113 Bộ luật Lao động 2019, người lao động làm việc đủ 12 tháng cho một người sử dụng lao động trong điều kiện lao động bình thường được nghỉ hằng năm hưởng nguyên lương là 12 ngày làm việc. Nếu chưa làm đủ 12 tháng thì số ngày nghỉ phép tỷ lệ với số tháng làm việc (khoản 2 Điều 113). Về thâm niên, theo Điều 114, cứ đủ 05 năm làm việc cho một người sử dụng lao động thì số ngày nghỉ hằng năm của người lao động được tăng thêm tương ứng 01 ngày.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 113,
                "clause": 1,
                "point": "a",
                "annex": None,
                "supporting_quote": "Người lao động làm việc đủ 12 tháng cho một người sử dụng lao động thì được nghỉ hằng năm, hưởng nguyên lương theo hợp đồng lao động như sau: a) 12 ngày làm việc đối với người làm công việc trong điều kiện bình thường"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 114,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Cứ đủ 05 năm làm việc cho một người sử dụng lao động thì số ngày nghỉ hằng năm của người lao động theo quy định tại khoản 1 Điều 113 của Bộ luật này được tăng thêm tương ứng 01 ngày."
            }
        ],
        "keywords": ["nghỉ phép năm", "12 ngày phép", "thâm niên 5 năm tăng 1 ngày", "Điều 113", "Điều 114"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art113", "labor_45_2019_qh14_art114"],
        "expected_answer_points": [
            "Người làm việc đủ 12 tháng trong điều kiện bình thường được nghỉ 12 ngày làm việc hưởng nguyên lương.",
            "Cứ đủ 05 năm làm việc thì được tăng thêm 01 ngày nghỉ phép năm theo Điều 114."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu số ngày nghỉ phép năm cơ bản và cơ chế cộng ngày theo thâm niên."
        }
    },
    {
        "id": "LD_010",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Những trường hợp nào người lao động được nghỉ việc riêng mà vẫn được hưởng nguyên lương theo quy định pháp luật lao động?",
        "ground_truth_answer": "Theo khoản 1 Điều 115 Bộ luật Lao động 2019, người lao động được nghỉ việc riêng mà vẫn hưởng nguyên lương và phải thông báo với người sử dụng lao động trong các trường hợp sau: a) Kết hôn: nghỉ 03 ngày; b) Con đẻ, con nuôi kết hôn: nghỉ 01 ngày; c) Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi; cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi của vợ hoặc chồng; vợ hoặc chồng; con đẻ, con nuôi chết: nghỉ 03 ngày.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 115,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động được nghỉ việc riêng mà vẫn hưởng nguyên lương và phải thông báo với người sử dụng lao động trong trường hợp sau đây: a) Kết hôn: nghỉ 03 ngày; b) Con đẻ, con nuôi kết hôn: nghỉ 01 ngày; c) Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi; cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi của vợ hoặc chồng; vợ hoặc chồng; con đẻ, con nuôi chết: nghỉ 03 ngày."
            }
        ],
        "keywords": ["nghỉ việc riêng hưởng nguyên lương", "kết hôn nghỉ 3 ngày", "tang chế nghỉ 3 ngày", "Điều 115"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art115"],
        "expected_answer_points": [
            "Kết hôn bản thân: nghỉ 03 ngày hưởng nguyên lương.",
            "Con đẻ, con nuôi kết hôn: nghỉ 01 ngày hưởng nguyên lương.",
            "Tứ thân phụ mẫu, vợ/chồng, con chết: nghỉ 03 ngày hưởng nguyên lương."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các trường hợp nghỉ việc riêng có hưởng nguyên lương theo Điều 115."
        }
    },
    {
        "id": "LD_011",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động trong trường hợp nào và mức khấu trừ tối đa hàng tháng là bao nhiêu?",
        "ground_truth_answer": "Theo Điều 102 Bộ luật Lao động 2019, người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của người sử dụng lao động theo quy định tại Điều 129. Người lao động có quyền được biết lý do khấu trừ tiền lương. Mức khấu trừ tiền lương hàng tháng không được quá 30% tiền lương thực lĩnh hàng tháng của người lao động sau khi đã trích nộp các khoản BHXH, BHYT, BHTN và thuế thu nhập cá nhân.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của người sử dụng lao động theo quy định tại Điều 129 của Bộ luật này."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Mức khấu trừ tiền lương hằng tháng không được quá 30% tiền lương thực lĩnh hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp, thuế thu nhập cá nhân."
            }
        ],
        "keywords": ["khấu trừ tiền lương", "tối đa 30%", "Điều 102", "Điều 129", "bồi thường thiệt hại"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art102"],
        "expected_answer_points": [
            "Chỉ được khấu trừ tiền lương để bồi thường thiệt hại tài sản theo Điều 129.",
            "Mức khấu trừ tối đa hàng tháng không được vượt quá 30% tiền lương thực lĩnh.",
            "Không được tùy tiện khấu trừ để phạt kỷ luật vi phạm."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu giới hạn và điều kiện khấu trừ tiền lương theo Điều 102."
        }
    },
    {
        "id": "LD_012",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Bộ luật Lao động 2019 quy định có những hình thức xử lý kỷ luật lao động nào?",
        "ground_truth_answer": "Theo Điều 124 Bộ luật Lao động 2019, người sử dụng lao động chỉ được áp dụng 04 hình thức xử lý kỷ luật lao động sau đây: 1. Khiển trách; 2. Kéo dài thời hạn nâng lương không quá 06 tháng; 3. Cách chức; 4. Sa thải. Pháp luật nghiêm cấm việc đặt ra thêm các hình thức kỷ luật khác không được pháp luật quy định.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 124,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hình thức xử lý kỷ luật lao động: 1. Khiển trách. 2. Kéo dài thời hạn nâng lương không quá 06 tháng. 3. Cách chức. 4. Sa thải."
            }
        ],
        "keywords": ["hình thức kỷ luật lao động", "Khiển trách", "Kéo dài thời hạn nâng lương", "Cách chức", "Sa thải", "Điều 124"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art124"],
        "expected_answer_points": [
            "Nêu đầy đủ 4 hình thức: Khiển trách, Kéo dài thời hạn nâng lương tối đa 6 tháng, Cách chức, Sa thải.",
            "Chỉ được áp dụng các hình thức do luật định theo Điều 124."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu 4 hình thức xử lý kỷ luật lao động hợp pháp."
        }
    },
    {
        "id": "LD_013",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Những hành vi nào bị nghiêm cấm đối với người sử dụng lao động khi xử lý kỷ luật lao động?",
        "ground_truth_answer": "Theo Điều 127 Bộ luật Lao động 2019, các hành vi bị nghiêm cấm khi xử lý kỷ luật lao động bao gồm: 1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân phẩm của người lao động; 2. Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động; 3. Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không được quy định trong nội quy lao động hoặc không thỏa thuận trong hợp đồng lao động đã giao kết hoặc pháp luật về lao động không có quy định.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 127,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Các hành vi bị nghiêm cấm khi xử lý kỷ luật lao động: 1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân phẩm của người lao động. 2. Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động. 3. Xử lý kỷ luật lao động đối với người lao động có hành vi vi phạm không được quy định trong nội quy lao động..."
            }
        ],
        "keywords": ["hành vi bị nghiêm cấm", "phạt tiền", "cắt lương", "kỷ luật lao động", "Điều 127"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art127"],
        "expected_answer_points": [
            "Cấm xâm phạm sức khỏe, danh dự, nhân phẩm của người lao động.",
            "Cấm dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật.",
            "Cấm xử lý hành vi không có trong nội quy hoặc hợp đồng hoặc pháp luật."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu trực tiếp 3 hành vi bị cấm khi xử lý kỷ luật tại Điều 127."
        }
    },
    {
        "id": "LD_014",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người sử dụng lao động được áp dụng hình thức xử lý kỷ luật sa thải trong những trường hợp cụ thể nào?",
        "ground_truth_answer": "Theo Điều 125 Bộ luật Lao động 2019, hình thức kỷ luật sa thải chỉ được áp dụng trong các trường hợp: 1) Người lao động có hành vi trộm cắp, tham ô, đánh bạc, cố ý gây thương tích, sử dụng ma túy tại nơi làm việc; 2) Tiết lộ bí mật kinh doanh, bí mật công nghệ, xâm phạm quyền sở hữu trí tuệ của NSDLĐ, có hành vi gây thiệt hại nghiêm trọng hoặc đe dọa gây thiệt hại đặc biệt nghiêm trọng về tài sản, lợi ích của NSDLĐ hoặc quấy rối tình dục tại nơi làm việc; 3) Người lao động bị xử lý kỷ luật kéo dài thời hạn nâng lương hoặc cách chức mà tái phạm trong thời gian chưa xóa kỷ luật; 4) Người lao động tự ý bỏ việc 05 ngày làm việc cộng dồn trong thời hạn 30 ngày hoặc 20 ngày làm việc cộng dồn trong thời hạn 365 ngày tính từ ngày đầu tiên tự ý bỏ việc mà không có lý do chính đáng.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 125,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hình thức xử lý kỷ luật sa thải được người sử dụng lao động áp dụng trong trường hợp sau đây: 1. Người lao động có hành vi trộm cắp, tham ô... 2. Tiết lộ bí mật kinh doanh... 3. Người lao động bị xử lý kỷ luật kéo dài thời hạn nâng lương hoặc cách chức mà tái phạm... 4. Người lao động tự ý bỏ việc 05 ngày làm việc cộng dồn trong thời hạn 30 ngày hoặc 20 ngày làm việc cộng dồn trong thời hạn 365 ngày..."
            }
        ],
        "keywords": ["kỷ luật sa thải", "Điều 125", "trộm cắp", "tự ý bỏ việc 5 ngày", "tái phạm"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art125"],
        "expected_answer_points": [
            "Hành vi trộm cắp, tham ô, đánh bạc, sử dụng ma túy, cố ý gây thương tích tại nơi làm việc.",
            "Tiết lộ bí mật, xâm phạm sở hữu trí tuệ, quấy rối tình dục, gây thiệt hại nghiêm trọng.",
            "Tái phạm khi đang chấp hành kỷ luật kéo dài nâng lương hoặc cách chức.",
            "Tự ý bỏ việc 05 ngày cộng dồn trong 30 ngày hoặc 20 ngày trong 365 ngày không có lý do chính đáng."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các căn cứ luật định để áp dụng kỷ luật sa thải theo Điều 125."
        }
    },
    {
        "id": "LD_015",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Nguyên tắc và trình tự xử lý kỷ luật lao động đối với người lao động được quy định như thế nào?",
        "ground_truth_answer": "Theo Điều 122 Bộ luật Lao động 2019 và Điều 70 Nghị định 145/2020/NĐ-CP, việc xử lý kỷ luật lao động phải tuân theo các nguyên tắc: 1) Người sử dụng lao động phải chứng minh được lỗi của người lao động; 2) Phải có sự tham gia của tổ chức đại diện người lao động tại cơ sở mà người lao động là thành viên; 3) Người lao động phải có mặt và có quyền tự bào chữa, nhờ luật sư hoặc tổ chức đại diện bào chữa (nếu là người chưa đủ 15 tuổi phải có người đại diện theo pháp luật); 4) Việc xử lý kỷ luật lao động phải được lập thành biên bản; 5) Không được áp dụng nhiều hình thức kỷ luật lao động cho một hành vi vi phạm; khi vi phạm nhiều hành vi chỉ áp dụng hình thức kỷ luật cao nhất; 6) Không được xử lý kỷ luật trong thời gian NLĐ nghỉ ốm đau, thai sản, nuôi con dưới 12 tháng tuổi hoặc đang bị tạm giữ, tạm giam.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 122,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Việc xử lý kỷ luật lao động được quy định như sau: a) Người sử dụng lao động phải chứng minh được lỗi của người lao động; b) Phải có sự tham gia của tổ chức đại diện người lao động tại cơ sở... c) Người lao động phải có mặt và có quyền tự bào chữa... d) Việc xử lý kỷ luật lao động phải được ghi thành biên bản."
            },
            {
                "law_id": "145/2020/NĐ-CP",
                "article_number": 70,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Trình tự, thủ tục xử lý kỷ luật lao động tại khoản 6 Điều 122 của Bộ luật Lao động được quy định như sau..."
            }
        ],
        "keywords": ["trình tự kỷ luật", "Điều 122", "chứng minh lỗi", "đại diện người lao động", "biên bản kỷ luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art122", "labor_145_2020_n_cp_art70_c1", "labor_145_2020_n_cp_art70_c2"],
        "expected_answer_points": [
            "Người sử dụng lao động có nghĩa vụ chứng minh lỗi của người lao động.",
            "Bắt buộc có sự tham gia của tổ chức đại diện người lao động tại cơ sở.",
            "Người lao động có quyền có mặt và tự bào chữa hoặc nhờ người bào chữa.",
            "Phải lập thành biên bản và không áp dụng nhiều hình thức kỷ luật cho một hành vi."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu nguyên tắc và quy trình họp xử lý kỷ luật lao động."
        }
    },
    {
        "id": "LD_016",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần lý do nhưng phải báo trước bao nhiêu ngày?",
        "ground_truth_answer": "Theo khoản 1 Điều 35 Bộ luật Lao động 2019, người lao động có quyền đơn phương chấm dứt hợp đồng lao động mà không cần lý do, nhưng phải báo trước cho người sử dụng lao động theo các thời hạn: a) Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động không xác định thời hạn; b) Ít nhất 30 ngày nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng; c) Ít nhất 03 ngày làm việc nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn dưới 12 tháng; d) Đối với một số ngành, nghề, công việc đặc thù thì thời hạn báo trước được thực hiện theo quy định của Chính phủ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 35,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động có quyền đơn phương chấm dứt hợp đồng lao động nhưng phải báo trước cho người sử dụng lao động như sau: a) Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động không xác định thời hạn; b) Ít nhất 30 ngày nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng; c) Ít nhất 03 ngày làm việc nếu làm việc theo hợp đồng lao động xác định thời hạn có thời hạn dưới 12 tháng"
            }
        ],
        "keywords": ["đơn phương chấm dứt hợp đồng", "Điều 35", "báo trước 45 ngày", "báo trước 30 ngày", "3 ngày làm việc"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art35"],
        "expected_answer_points": [
            "Hợp đồng không xác định thời hạn: báo trước ít nhất 45 ngày.",
            "Hợp đồng xác định thời hạn từ 12 - 36 tháng: báo trước ít nhất 30 ngày.",
            "Hợp đồng xác định thời hạn dưới 12 tháng: báo trước ít nhất 03 ngày làm việc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu thời hạn báo trước khi người lao động đơn phương chấm dứt HĐLĐ."
        }
    },
    {
        "id": "LD_017",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Những trường hợp nào người lao động có quyền đơn phương chấm dứt hợp đồng lao động mà không cần phải báo trước?",
        "ground_truth_answer": "Theo khoản 2 Điều 35 Bộ luật Lao động 2019, người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần báo trước trong 07 trường hợp sau: a) Không được bố trí theo đúng công việc, địa điểm làm việc hoặc không được bảo đảm điều kiện làm việc đã thỏa thuận; b) Không được trả đủ lương hoặc trả lương không đúng thời hạn; c) Bị người sử dụng lao động ngược đãi, đánh đập hoặc có lời nói, hành vi nhục mạ, hành vi làm ảnh hưởng đến sức khỏe, nhân phẩm, danh dự; bị cưỡng bức lao động; d) Bị quấy rối tình dục tại nơi làm việc; đ) Lao động nữ mang thai phải nghỉ việc theo chỉ định y tế; e) Đủ tuổi nghỉ hưu theo quy định; g) Người sử dụng lao động cung cấp thông tin không trung thực làm ảnh hưởng đến việc thực hiện HĐLĐ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 35,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần báo trước trong trường hợp sau đây: a) Không được bố trí theo đúng công việc, địa điểm làm việc... b) Không được trả đủ lương hoặc trả lương không đúng thời hạn... c) Bị người sử dụng lao động ngược đãi, đánh đập... d) Bị quấy rối tình dục tại nơi làm việc..."
            }
        ],
        "keywords": ["không cần báo trước", "khoản 2 Điều 35", "chậm trả lương", "ngược đãi", "quấy rối tình dục"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art35"],
        "expected_answer_points": [
            "Không được bố trí đúng công việc, địa điểm làm việc hoặc điều kiện đã thỏa thuận.",
            "Không được trả đủ lương hoặc chậm trả lương.",
            "Bị ngược đãi, nhục mạ, cưỡng bức lao động hoặc quấy rối tình dục tại nơi làm việc.",
            "Lao động nữ mang thai có chỉ định y tế phải nghỉ việc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu các trường hợp miễn báo trước cho NLĐ tại khoản 2 Điều 35."
        }
    },
    {
        "id": "LD_018",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Khi chấm dứt hợp đồng lao động, người sử dụng lao động có trách nhiệm thanh toán các khoản tiền và chốt sổ bảo hiểm xã hội trong thời hạn bao lâu?",
        "ground_truth_answer": "Theo khoản 1 và khoản 3 Điều 48 Bộ luật Lao động 2019: Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ các khoản tiền có liên quan đến quyền lợi của mỗi bên. Thời hạn này có thể kéo dài nhưng không được quá 30 ngày trong một số trường hợp đặc biệt (doanh nghiệp chấm dứt hoạt động, thay đổi cơ cấu công nghệ, thiên tai, hỏa hoạn). Ngoài ra, người sử dụng lao động có trách nhiệm hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy tờ khác đã giữ của người lao động (khoản 3 Điều 48).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ các khoản tiền có liên quan đến quyền lợi của mỗi bên, trừ trường hợp sau đây có thể kéo dài nhưng không được quá 30 ngày..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 3,
                "point": "a",
                "annex": None,
                "supporting_quote": "Người sử dụng lao động có trách nhiệm sau đây: a) Hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy tờ khác nếu người sử dụng lao động đã giữ của người lao động"
            }
        ],
        "keywords": ["thanh toán khi chấm dứt hợp đồng", "thời hạn 14 ngày", "tối đa 30 ngày", "chốt sổ BHXH", "Điều 48"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art48"],
        "expected_answer_points": [
            "Thời hạn thanh toán đầy đủ các khoản tiền là 14 ngày làm việc (tối đa không quá 30 ngày trong trường hợp đặc biệt).",
            "Trách nhiệm hoàn thành thủ tục xác nhận thời gian đóng BHXH, BHTN và trả lại sổ BHXH.",
            "Hoàn trả toàn bộ bản chính giấy tờ của người lao động nếu có giữ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu thời hạn thanh toán và nghĩa vụ hoàn tất thủ tục BHXH theo Điều 48."
        }
    },
    {
        "id": "LD_019",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Điều kiện để người lao động được hưởng trợ cấp thôi việc và cách tính tiền trợ cấp thôi việc theo Bộ luật Lao động 2019 như thế nào?",
        "ground_truth_answer": "Theo Điều 46 Bộ luật Lao động 2019, người sử dụng lao động có trách nhiệm trả trợ cấp thôi việc cho người lao động đã làm việc thường xuyên cho mình từ đủ 12 tháng trở lên khi chấm dứt hợp đồng lao động theo các trường hợp luật định (trừ trường hợp NLĐ đủ tuổi nghỉ hưu hoặc bị sa thải, hoặc NLĐ đơn phương chấm dứt trái pháp luật). Mức trợ cấp: Mỗi năm làm việc được trợ cấp một nửa tháng tiền lương. Thời gian làm việc để tính trợ cấp thôi việc là tổng thời gian NLĐ đã làm việc thực tế trừ đi thời gian đã tham gia bảo hiểm thất nghiệp và thời gian làm việc đã được chi trả trợ cấp thôi việc/mất việc làm. Tiền lương để tính trợ cấp thôi việc là tiền lương bình quân của 06 tháng liền kề theo HĐLĐ trước khi nghỉ việc.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 46,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Khi hợp đồng lao động chấm dứt theo quy định tại các khoản 1, 2, 3, 4, 6, 7, 9 và 10 Điều 34 của Bộ luật này thì người sử dụng lao động có trách nhiệm trả trợ cấp thôi việc cho người lao động đã làm việc thường xuyên cho mình từ đủ 12 tháng trở lên, mỗi năm làm việc được trợ cấp một nửa tháng tiền lương, trừ trường hợp đủ điều kiện hưởng lương hưu theo quy định của pháp luật về bảo hiểm xã hội và trường hợp quy định tại điểm e khoản 1 Điều 36 của Bộ luật này."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 46,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời gian làm việc để tính trợ cấp thôi việc là tổng thời gian người lao động đã làm việc thực tế cho người sử dụng lao động trừ đi thời gian người lao động đã tham gia bảo hiểm thất nghiệp theo quy định của pháp luật về bảo hiểm thất nghiệp và thời gian làm việc đã được người sử dụng lao động chi trả trợ cấp thôi việc, trợ cấp mất việc làm."
            }
        ],
        "keywords": ["trợ cấp thôi việc", "Điều 46", "mỗi năm nửa tháng lương", "trừ thời gian đóng BHTN", "bình quân 6 tháng"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art46"],
        "expected_answer_points": [
            "Điều kiện: làm việc thường xuyên từ đủ 12 tháng trở lên và chấm dứt HĐLĐ hợp pháp.",
            "Mức trợ cấp: mỗi năm làm việc tính bằng một nửa tháng tiền lương.",
            "Thời gian tính trợ cấp loại trừ thời gian đã tham gia BHTN.",
            "Tiền lương căn cứ tính là bình quân 06 tháng tiền lương liền kề trước khi nghỉ việc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu điều kiện và công thức tính trợ cấp thôi việc theo Điều 46."
        }
    },
    {
        "id": "LD_020",
        "domain": "lao_dong",
        "question_type": "direct",
        "question": "Người sử dụng lao động phải gánh chịu những nghĩa vụ tài chính và trách nhiệm gì khi đơn phương chấm dứt hợp đồng lao động trái pháp luật?",
        "ground_truth_answer": "Theo Điều 41 Bộ luật Lao động 2019, khi đơn phương chấm dứt HĐLĐ trái pháp luật, người sử dụng lao động có các nghĩa vụ: 1) Phải nhận người lao động trở lại làm việc theo HĐLĐ đã giao kết; 2) Phải trả tiền lương, đóng BHXH, BHYT, BHTN trong những ngày người lao động không được làm việc và phải trả thêm cho người lao động một khoản tiền ít nhất bằng 02 tháng tiền lương theo HĐLĐ; 3) Trường hợp vi phạm thời hạn báo trước thì phải trả thêm một khoản tiền tương ứng với tiền lương theo HĐLĐ trong những ngày không báo trước; 4) Nếu người lao động không muốn tiếp tục làm việc thì ngoài các khoản trên, NSDLĐ phải trả trợ cấp thôi việc theo Điều 46; 5) Nếu NSDLĐ không muốn nhận lại và NLĐ đồng ý thì hai bên thỏa thuận khoản tiền bồi thường thêm ít nhất bằng 02 tháng tiền lương để chấm dứt HĐLĐ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 41,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Phải nhận người lao động trở lại làm việc theo hợp đồng lao động đã giao kết; phải trả tiền lương, đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp trong những ngày người lao động không được làm việc và phải trả thêm cho người lao động một khoản tiền ít nhất bằng 02 tháng tiền lương theo hợp đồng lao động."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 41,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp vi phạm quy định về thời hạn báo trước quy định tại khoản 2 Điều 36 của Bộ luật này thì phải trả một khoản tiền tương ứng với tiền lương theo hợp đồng lao động trong những ngày không báo trước."
            }
        ],
        "keywords": ["đơn phương chấm dứt trái luật", "Điều 41", "nhận lại làm việc", "ít nhất 2 tháng lương", "tiền lương ngày không báo trước"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art41"],
        "expected_answer_points": [
            "Bắt buộc nhận NLĐ trở lại làm việc và truy lĩnh lương, đóng BHXH trong thời gian không được làm.",
            "Bồi thường thêm ít nhất 02 tháng tiền lương theo HĐLĐ.",
            "Bồi thường tiền tương ứng ngày không báo trước nếu vi phạm thời hạn báo trước.",
            "Chi trả trợ cấp thôi việc nếu người lao động không muốn trở lại làm việc."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tra cứu nghĩa vụ của NSDLĐ khi chấm dứt hợp đồng trái luật theo Điều 41."
        }
    },

    # =========================================================================
    # SCENARIO QUESTIONS (LD_021 - LD_040)
    # =========================================================================
    {
        "id": "LD_021",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Nam đang thử việc vị trí nhân viên IT với mức lương thỏa thuận 10 triệu đồng/tháng. Trong tháng, anh Nam đi muộn 2 lần (mỗi lần 15 phút) và bị công ty trừ 1 triệu đồng tiền lương trực tiếp vào kỳ trả lương, đồng thời công ty chỉ trả lương thử việc 80% lương chính thức. Công ty xử lý như vậy có đúng luật không?",
        "ground_truth_answer": "Việc xử lý của công ty là vi phạm pháp luật lao động ở cả hai nội dung: Thứ nhất, theo Điều 26 Bộ luật Lao động 2019, tiền lương trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó; việc công ty chỉ trả 80% là vi phạm và bị xử phạt theo điểm a khoản 2 Điều 10 Nghị định 12/2022/NĐ-CP (hoặc Điều 17 đối với tiền lương). Thứ hai, theo Điều 102 và khoản 2 Điều 127 Bộ luật Lao động 2019, người sử dụng lao động chỉ được khấu trừ tiền lương để bồi thường thiệt hại do làm hư hỏng tài sản theo Điều 129; nghiêm cấm việc dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động. Hành vi trừ 1 triệu đồng vì đi muộn là trái luật và bị phạt tiền từ 20 đến 40 triệu đồng theo khoản 3 Điều 19 Nghị định 12/2022/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 26,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của người sử dụng lao động theo quy định tại Điều 129 của Bộ luật này."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 127,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 10,
                "clause": 2,
                "point": "a",
                "annex": None,
                "supporting_quote": "Trả lương cho người lao động trong thời gian thử việc thấp hơn mức quy định tại Điều 26 của Bộ luật Lao động"
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 19,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Phạt tiền từ 20.000.000 đồng đến 40.000.000 đồng đối với người sử dụng lao động khi có một trong các hành vi sau đây: Dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ luật lao động"
            }
        ],
        "keywords": ["thử việc 80%", "trừ tiền đi muộn", "Điều 26", "Điều 102", "Điều 127", "Nghị định 12/2022"],
        "relevant_chunk_ids": [
            "labor_45_2019_qh14_art26",
            "labor_45_2019_qh14_art102",
            "labor_45_2019_qh14_art127",
            "labor_12_2022_n_cp_art10",
            "labor_12_2022_n_cp_art19_c3"
        ],
        "expected_answer_points": [
            "Khẳng định trả lương thử việc 80% là vi phạm Điều 26 BLLĐ (luật yêu cầu tối thiểu 85%).",
            "Khẳng định trừ lương 1 triệu vì đi muộn là phạt tiền cắt lương trái khoản 2 Điều 127 và Điều 102.",
            "Trích dẫn chế tài xử phạt theo Nghị định 12/2022/NĐ-CP và yêu cầu công ty hoàn trả số tiền đã trừ trái phép."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống kết hợp vi phạm mức lương thử việc và phạt cắt lương trái luật."
        }
    },
    {
        "id": "LD_022",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Chị Lan là nhân viên kế toán, trong quá trình làm việc do sơ suất làm rơi vỡ một máy in của công ty có giá trị thiệt hại 6 triệu đồng. Lương thực lĩnh hàng tháng của chị Lan là 10 triệu đồng. Công ty quyết định khấu trừ trực tiếp 5 triệu đồng (50% lương) vào tiền lương tháng đó để bù tiền máy in. Cách khấu trừ của công ty có đúng pháp luật không?",
        "ground_truth_answer": "Cách khấu trừ của công ty là vi phạm pháp luật lao động. Theo khoản 1 Điều 129 Bộ luật Lao động 2019, người lao động làm hư hỏng thiết bị do sơ suất với giá trị thiệt hại không quá 10 tháng lương tối thiểu vùng thì chỉ phải bồi thường nhiều nhất là 03 tháng tiền lương và được khấu trừ dần vào lương theo quy định tại Điều 102. Theo khoản 3 Điều 102, mức khấu trừ tiền lương hàng tháng không được quá 30% tiền lương thực lĩnh hàng tháng của người lao động. Với mức lương thực lĩnh 10 triệu đồng, công ty chỉ được khấu trừ tối đa 3 triệu đồng/tháng. Việc công ty trừ 5 triệu đồng (50% lương) là vượt trần cho phép và vi phạm pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Mức khấu trừ tiền lương hằng tháng không được quá 30% tiền lương thực lĩnh hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp, thuế thu nhập cá nhân."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 129,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động làm hư hỏng dụng cụ, thiết bị hoặc có hành vi khác gây thiệt hại tài sản của người sử dụng lao động thì phải bồi thường theo quy định của pháp luật hoặc nội quy lao động của người sử dụng lao động. Trường hợp người lao động gây thiệt hại không nghiêm trọng do sơ suất với giá trị không quá 10 tháng lương tối thiểu vùng... thì người lao động phải bồi thường nhiều nhất là 03 tháng tiền lương và bị khấu trừ hằng tháng vào lương theo quy định tại khoản 3 Điều 102 của Bộ luật này."
            }
        ],
        "keywords": ["làm hỏng máy in", "khấu trừ 50% lương", "tối đa 30%", "Điều 102", "Điều 129"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art102", "labor_45_2019_qh14_art129"],
        "expected_answer_points": [
            "Khẳng định công ty khấu trừ 50% lương là trái pháp luật.",
            "Căn cứ khoản 3 Điều 102: mức khấu trừ tối đa chỉ là 30% lương thực lĩnh hàng tháng (tối đa 3 triệu đồng).",
            "Căn cứ khoản 1 Điều 129 về bồi thường thiệt hại sơ suất không nghiêm trọng và hình thức trừ dần."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng giới hạn khấu trừ lương tối đa 30% theo Điều 102 và 129."
        }
    },
    {
        "id": "LD_023",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Bạn Tuấn tốt nghiệp trung học phổ thông, được một cửa hàng tiện lợi tuyển dụng làm nhân viên bán hàng và thu ngân. Cửa hàng yêu cầu Tuấn phải ký hợp đồng thử việc thời hạn 3 tháng với mức lương 4 triệu đồng/tháng. Việc yêu cầu thử việc 3 tháng của cửa hàng có đúng luật không?",
        "ground_truth_answer": "Yêu cầu thử việc 3 tháng của cửa hàng là hoàn toàn trái pháp luật. Theo Điều 25 Bộ luật Lao động 2019, thời gian thử việc tối đa đối với công việc có chức danh nghề nghiệp cần trình độ trung cấp, công nhân kỹ thuật là không quá 30 ngày, và đối với công việc khác (như nhân viên bán hàng phổ thông) là không quá 06 ngày làm việc. Mức thời gian thử việc 3 tháng chỉ được phép áp dụng đối với người quản lý doanh nghiệp (tối đa 180 ngày) hoặc công việc cần trình độ cao đẳng, đại học (tối đa 60 ngày). Việc bắt nhân viên bán hàng phổ thông thử việc 3 tháng vi phạm quy định về thời gian thử việc và bị xử phạt từ 2.000.000 đồng đến 5.000.000 đồng theo điểm a khoản 2 Điều 10 Nghị định 12/2022/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 25,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "3. Không quá 30 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật trung cấp, công nhân kỹ thuật, nhân viên nghiệp vụ; 4. Không quá 06 ngày làm việc đối với công việc khác."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 10,
                "clause": 2,
                "point": "a",
                "annex": None,
                "supporting_quote": "Phạt tiền từ 2.000.000 đồng đến 5.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây: a) Yêu cầu thử việc quá thời gian quy định tại Điều 25 của Bộ luật Lao động"
            }
        ],
        "keywords": ["thử việc 3 tháng", "nhân viên bán hàng", "tối đa 30 ngày", "6 ngày làm việc", "Điều 25", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art25", "labor_12_2022_n_cp_art10"],
        "expected_answer_points": [
            "Khẳng định yêu cầu thử việc 3 tháng đối với nhân viên bán hàng phổ thông là trái luật.",
            "Căn cứ Điều 25 BLLĐ: công việc phổ thông thử việc không quá 06 ngày làm việc (hoặc tối đa 30 ngày nếu có chứng chỉ trung cấp).",
            "Nêu mức phạt từ 2 đến 5 triệu đồng theo Nghị định 12/2022/NĐ-CP đối với NSDLĐ."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm trần thời gian thử việc đối với lao động phổ thông."
        }
    },
    {
        "id": "LD_024",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Bình bị sốt xuất huyết nặng phải nhập viện điều trị nội trú 6 ngày liên tiếp trong tháng và có đầy đủ giấy xác nhận ra viện của bệnh viện đa khoa. Khi trở lại làm việc, giám đốc công ty ra quyết định sa thải anh Bình với lý do anh tự ý nghỉ việc quá 05 ngày cộng dồn trong 30 ngày theo Điều 125 Bộ luật Lao động. Quyết định sa thải này có hợp pháp không?",
        "ground_truth_answer": "Quyết định sa thải của công ty là hoàn toàn trái pháp luật. Theo khoản 4 Điều 125 Bộ luật Lao động 2019, người sử dụng lao động chỉ được áp dụng hình thức sa thải khi người lao động tự ý bỏ việc 05 ngày làm việc cộng dồn trong thời hạn 30 ngày 'mà không có lý do chính đáng'. Các trường hợp được coi là có lý do chính đáng bao gồm thiên tai, hỏa hoạn, bản thân hoặc thân nhân bị ốm có xác nhận của cơ sở khám bệnh, chữa bệnh có thẩm quyền và trường hợp khác quy định trong nội quy lao động. Vì anh Bình có đầy đủ giấy ra viện hợp lệ của bệnh viện, đây là lý do chính đáng, do đó công ty không có quyền sa thải. Hành vi này cấu thành hành vi sa thải trái pháp luật theo Điều 41 BLLĐ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 125,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động tự ý bỏ việc 05 ngày làm việc cộng dồn trong thời hạn 30 ngày hoặc 20 ngày làm việc cộng dồn trong thời hạn 365 ngày... mà không có lý do chính đáng. Trường hợp được coi là có lý do chính đáng bao gồm thiên tai, hỏa hoạn, bản thân, thân nhân bị ốm có xác nhận của cơ sở khám bệnh, chữa bệnh có thẩm quyền..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 41,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nghĩa vụ của người sử dụng lao động khi đơn phương chấm dứt hợp đồng lao động trái pháp luật"
            }
        ],
        "keywords": ["sa thải vì nghỉ ốm", "nghỉ 5 ngày có giấy viện", "lý do chính đáng", "Điều 125", "sa thải trái luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art125", "labor_45_2019_qh14_art41"],
        "expected_answer_points": [
            "Khẳng định quyết định sa thải là trái pháp luật.",
            "Chỉ được sa thải nếu tự ý bỏ việc mà 'không có lý do chính đáng'.",
            "Bản thân ốm đau có xác nhận của bệnh viện là lý do chính đáng theo khoản 4 Điều 125.",
            "Công ty phải chịu các trách nhiệm do sa thải trái pháp luật theo Điều 41."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống sa thải trái luật do nghỉ ốm có chứng nhận y tế hợp pháp."
        }
    },
    {
        "id": "LD_025",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Giám đốc công ty phát hiện nhân viên Cường làm mất một chiếc máy tính xách tay của công ty. Giám đốc lập tức gọi Cường vào phòng riêng, yêu cầu ký nhận biên bản kỷ luật và ký quyết định sa thải ngay trong ngày mà không mời đại diện công đoàn cơ sở và không mở phiên họp xử lý kỷ luật. Trình tự sa thải của giám đốc có đúng luật không?",
        "ground_truth_answer": "Trình tự sa thải của giám đốc là hoàn toàn trái pháp luật. Theo khoản 1 Điều 122 Bộ luật Lao động 2019 và Điều 70 Nghị định 145/2020/NĐ-CP, việc xử lý kỷ luật lao động bắt buộc phải tuân theo quy trình chặt chẽ: NSDLĐ phải thông báo trước nội dung, thời gian, địa điểm họp xử lý kỷ luật cho tổ chức đại diện người lao động tại cơ sở, người lao động và người bào chữa; cuộc họp kỷ luật phải có sự tham dự của đại diện công đoàn cơ sở và phải được lập thành biên bản có chữ ký của các thành phần tham dự. Việc giám đốc tự ý gọi riêng vào phòng và ký quyết định sa thải ngay trong ngày vi phạm nghiêm trọng về trình tự, thủ tục luật định, khiến quyết định sa thải bị coi là vô hiệu và trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 122,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Việc xử lý kỷ luật lao động được quy định như sau: a) Người sử dụng lao động phải chứng minh được lỗi của người lao động; b) Phải có sự tham gia của tổ chức đại diện người lao động tại cơ sở mà người lao động đang bị xử lý kỷ luật là thành viên; c) Người lao động phải có mặt và có quyền tự bào chữa..."
            },
            {
                "law_id": "145/2020/NĐ-CP",
                "article_number": 70,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Trình tự, thủ tục xử lý kỷ luật lao động tại khoản 6 Điều 122 của Bộ luật Lao động được quy định như sau: 1. Khi phát hiện người lao động có hành vi vi phạm kỷ luật lao động tại thời điểm xảy ra hành vi vi phạm, người sử dụng lao động tiến hành lập biên bản vi phạm..."
            }
        ],
        "keywords": ["trình tự sa thải", "không có công đoàn", "Điều 122", "Nghị định 145/2020", "sa thải trái luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art122", "labor_145_2020_n_cp_art70_c1", "labor_145_2020_n_cp_art70_c2"],
        "expected_answer_points": [
            "Khẳng định trình tự sa thải là trái pháp luật và vi phạm thủ tục tố tụng lao động.",
            "Bắt buộc phải có sự tham gia của tổ chức đại diện người lao động (công đoàn) theo điểm b khoản 1 Điều 122.",
            "Phải thông báo phiên họp trước và lập biên bản phiên họp xử lý kỷ luật theo Nghị định 145/2020/NĐ-CP."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm nghiêm trọng trình tự, thủ tục tổ chức họp kỷ luật sa thải."
        }
    },
    {
        "id": "LD_026",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Công ty phần mềm X khi tuyển dụng kỹ sư lập trình Dũng yêu cầu Dũng phải nộp bản chính bằng tốt nghiệp đại học gốc và đóng 20 triệu đồng tiền ký quỹ bảo đảm không nhảy việc trong 2 năm. Công ty cam kết sẽ trả lại tiền và bằng sau khi hết hợp đồng. Yêu cầu của công ty X có được pháp luật cho phép không?",
        "ground_truth_answer": "Yêu cầu của công ty X là hành vi bị pháp luật nghiêm cấm. Theo Điều 17 Bộ luật Lao động 2019, người sử dụng lao động không được làm các hành vi sau khi giao kết, thực hiện HĐLĐ: 1) Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động; 2) Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động. Cả hai hành vi giữ bằng đại học gốc và thu 20 triệu đồng tiền ký quỹ đều vi phạm nghiêm trọng và sẽ bị phạt tiền từ 20.000.000 đồng đến 25.000.000 đồng đối với hành vi giữ văn bằng (điểm a khoản 2 Điều 9 NĐ 12/2022/NĐ-CP) và bị phạt từ 20.000.000 đồng đến 25.000.000 đồng đối với hành vi giữ tiền bảo đảm (điểm b khoản 2 Điều 9 NĐ 12/2022/NĐ-CP), đồng thời buộc trả lại đầy đủ tiền và bằng gốc.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 17,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động: 1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động. 2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 9,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Phạt tiền từ 20.000.000 đồng đến 25.000.000 đồng đối với người sử dụng lao động có một trong các hành vi sau đây: a) Giữ bản chính giấy tờ tùy thân, văn bằng hoặc chứng chỉ... b) Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác..."
            }
        ],
        "keywords": ["giữ bằng đại học gốc", "đặt cọc tiền ký quỹ", "hành vi bị cấm", "Điều 17", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art17", "labor_12_2022_n_cp_art9_c1_2"],
        "expected_answer_points": [
            "Khẳng định cả hai yêu cầu giữ bằng gốc và đóng tiền ký quỹ đều là hành vi bị cấm tuyệt đối theo Điều 17 BLLĐ.",
            "Căn cứ điểm a, điểm b khoản 2 Điều 9 Nghị định 12/2022/NĐ-CP về mức phạt từ 20 - 25 triệu đồng cho mỗi hành vi.",
            "NSDLĐ buộc phải hoàn trả ngay bằng gốc và số tiền đã giữ cho người lao động."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống kết hợp hai hành vi vi phạm điều cấm tại Điều 17 BLLĐ."
        }
    },
    {
        "id": "LD_027",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Giang ký hợp đồng lao động xác định thời hạn 2 năm với công ty may mặc. Khi hợp đồng mới thực hiện được 6 tháng, công ty gửi thông báo cho anh Giang nghỉ việc sau 15 ngày với lý do 'năng suất làm việc chưa đạt kỳ vọng của ban giám đốc', trong khi công ty chưa từng ban hành quy chế đánh giá mức độ hoàn thành công việc. Công ty chấm dứt HĐLĐ như vậy có hợp pháp không?",
        "ground_truth_answer": "Hành vi của công ty là đơn phương chấm dứt hợp đồng lao động trái pháp luật vì vi phạm cả về lý do lẫn thời hạn báo trước. Thứ nhất, theo điểm a khoản 1 Điều 36 Bộ luật Lao động 2019, người sử dụng lao động chỉ được đơn phương chấm dứt khi NLĐ thường xuyên không hoàn thành công việc theo tiêu chí đánh giá trong quy chế do NSDLĐ ban hành sau khi tham khảo ý kiến tổ chức đại diện người lao động; việc công ty chưa có quy chế đánh giá nhưng lấy cớ 'chưa đạt kỳ vọng' là không có căn cứ pháp lý. Thứ hai, đối với hợp đồng lao động xác định thời hạn từ 12 đến 36 tháng, công ty phải báo trước ít nhất 30 ngày theo điểm b khoản 2 Điều 36; việc chỉ báo trước 15 ngày là vi phạm thời hạn báo trước. Do đó, công ty đã đơn phương chấm dứt HĐLĐ trái pháp luật và phải gánh chịu các nghĩa vụ bồi thường theo Điều 41 BLLĐ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 36,
                "clause": 1,
                "point": "a",
                "annex": None,
                "supporting_quote": "Người lao động thường xuyên không hoàn thành công việc theo hợp đồng lao động được xác định theo tiêu chí đánh giá mức độ hoàn thành công việc trong quy chế của người sử dụng lao động. Quy chế đánh giá mức độ hoàn thành công việc do người sử dụng lao động ban hành nhưng phải tham khảo ý kiến tổ chức đại diện người lao động tại cơ sở..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 36,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "Ít nhất 30 ngày nếu là hợp đồng lao động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 41,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nghĩa vụ của người sử dụng lao động khi đơn phương chấm dứt hợp đồng lao động trái pháp luật"
            }
        ],
        "keywords": ["đơn phương chấm dứt trái luật", "chưa có quy chế đánh giá", "báo trước 15 ngày", "Điều 36", "Điều 41"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art36", "labor_45_2019_qh14_art41"],
        "expected_answer_points": [
            "Khẳng định công ty chấm dứt HĐLĐ trái pháp luật.",
            "Lý do không hợp pháp vì thiếu quy chế đánh giá mức độ hoàn thành công việc theo điểm a khoản 1 Điều 36.",
            "Vi phạm thời hạn báo trước: HĐLĐ 2 năm phải báo trước ít nhất 30 ngày, báo trước 15 ngày là sai luật.",
            "Công ty phải bồi thường theo Điều 41 BLLĐ 2019."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống NSDLĐ đơn phương chấm dứt vi phạm cả lý do và thời hạn báo trước."
        }
    },
    {
        "id": "LD_028",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Chị Hoa đang mang thai tháng thứ 5, làm việc theo hợp đồng lao động xác định thời hạn 1 năm. Giám đốc công ty ra quyết định đơn phương chấm dứt hợp đồng lao động với chị Hoa với lý do công ty đang gặp khó khăn và thu hẹp quy mô sản xuất. Quyết định của giám đốc có đúng luật không?",
        "ground_truth_answer": "Quyết định của giám đốc là hoàn toàn trái pháp luật. Theo khoản 3 Điều 37 Bộ luật Lao động 2019, người sử dụng lao động không được thực hiện quyền đơn phương chấm dứt hợp đồng lao động đối với lao động nữ mang thai, nghỉ thai sản hoặc đang nuôi con dưới 12 tháng tuổi. Đồng thời, theo khoản 3 Điều 137, người sử dụng lao động không được sa thải hoặc đơn phương chấm dứt hợp đồng lao động đối với người lao động vì lý do kết hôn, mang thai, nghỉ thai sản, nuôi con dưới 12 tháng tuổi, trừ trường hợp NSDLĐ là cá nhân chết hoặc tổ chức chấm dứt hoạt động. Việc chấm dứt HĐLĐ đối với chị Hoa là hành vi đơn phương chấm dứt trái pháp luật theo Điều 41 và bị xử phạt theo Nghị định 12/2022/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 37,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Trường hợp người sử dụng lao động không được thực hiện quyền đơn phương chấm dứt hợp đồng lao động: ... 3. Lao động nữ mang thai; người lao động đang nghỉ thai sản hoặc nuôi con dưới 12 tháng tuổi."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 137,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động không được sa thải hoặc đơn phương chấm dứt hợp đồng lao động đối với người lao động vì lý do kết hôn, mang thai, nghỉ thai sản, nuôi con dưới 12 tháng tuổi..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 41,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Nghĩa vụ của người sử dụng lao động khi đơn phương chấm dứt hợp đồng lao động trái pháp luật"
            }
        ],
        "keywords": ["chấm dứt HĐLĐ lao động nữ mang thai", "mang thai tháng thứ 5", "Điều 37", "Điều 137", "Điều 41"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art37", "labor_45_2019_qh14_art137", "labor_45_2019_qh14_art41"],
        "expected_answer_points": [
            "Khẳng định quyết định của giám đốc là trái pháp luật.",
            "Căn cứ khoản 3 Điều 37: nghiêm cấm NSDLĐ đơn phương chấm dứt HĐLĐ khi lao động nữ mang thai.",
            "Căn cứ khoản 3 Điều 137 về chế độ bảo vệ thai sản đối với lao động nữ.",
            "NSDLĐ phải nhận chị Hoa trở lại làm việc và bồi thường theo Điều 41."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống bảo vệ lao động nữ mang thai khỏi bị đơn phương chấm dứt HĐLĐ."
        }
    },
    {
        "id": "LD_029",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Hùng nộp đơn xin thôi việc đúng thời hạn báo trước 45 ngày và đã hoàn tất bàn giao công việc vào ngày 01/10. Đến ngày 15/11 (đã quá 45 ngày kể từ ngày nghỉ việc), công ty vẫn không chi trả tiền lương tháng cuối cùng và giữ lại sổ bảo hiểm xã hội của anh Hùng với lý do chưa tuyển được nhân sự thay thế. Công ty hành xử như vậy có đúng luật không và anh Hùng có quyền gì?",
        "ground_truth_answer": "Hành vi của công ty là vi phạm pháp luật lao động nghiêm trọng. Theo khoản 1 Điều 48 Bộ luật Lao động 2019, trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ các khoản tiền liên quan đến quyền lợi của mỗi bên (kể cả trường hợp đặc biệt cũng không quá 30 ngày). Việc công ty quá 45 ngày chưa trả lương là trái luật. Đồng thời, theo điểm a khoản 3 Điều 48, người sử dụng lao động bắt buộc phải hoàn thành thủ tục xác nhận thời gian đóng BHXH, BHTN và trả lại cùng bản chính giấy tờ khác cho người lao động; việc lấy lý do chưa tuyển được người để giữ sổ BHXH là hoàn toàn không có căn cứ pháp lý. Anh Hùng có quyền làm đơn khiếu nại tới Thanh tra Sở Lao động - Thương binh và Xã hội hoặc khởi kiện ra Tòa án nhân dân để buộc công ty thanh toán lương kèm tiền lãi chậm trả và hoàn trả sổ BHXH.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ các khoản tiền có liên quan đến quyền lợi của mỗi bên, trừ trường hợp sau đây có thể kéo dài nhưng không được quá 30 ngày"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 3,
                "point": "a",
                "annex": None,
                "supporting_quote": "Người sử dụng lao động có trách nhiệm sau đây: a) Hoàn thành thủ tục xác nhận thời gian đóng bảo hiểm xã hội, bảo hiểm thất nghiệp và trả lại cùng với bản chính giấy tờ khác nếu người sử dụng lao động đã giữ của người lao động"
            }
        ],
        "keywords": ["chậm trả lương sau nghỉ việc", "giữ sổ BHXH", "quá 14 ngày làm việc", "Điều 48", "khiếu nại lao động"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art48"],
        "expected_answer_points": [
            "Công ty vi phạm thời hạn thanh toán theo khoản 1 Điều 48 (tối đa 14 ngày làm việc, gia hạn không quá 30 ngày).",
            "Công ty vi phạm nghĩa vụ chốt và hoàn trả sổ BHXH theo điểm a khoản 3 Điều 48.",
            "Anh Hùng có quyền khiếu nại lên Phòng/Sở LĐ-TB&XH hoặc khởi kiện ra Tòa án để yêu cầu trả lương và bồi thường."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống NSDLĐ chậm trả tiền lương và giam sổ BHXH khi chấm dứt HĐLĐ."
        }
    },
    {
        "id": "LD_030",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Do đơn hàng xuất khẩu gấp, công ty may mặc yêu cầu công nhân tăng ca mỗi ngày 4 tiếng (tổng cộng 12 giờ làm việc/ngày) liên tục 15 ngày trong tháng (tổng số giờ làm thêm trong tháng là 60 giờ) và thông báo ai từ chối tăng ca sẽ bị cắt tiền thưởng chuyên cần. Việc tổ chức làm thêm giờ của công ty có vi phạm pháp luật không?",
        "ground_truth_answer": "Việc tổ chức làm thêm giờ của công ty vi phạm pháp luật lao động nghiêm trọng ở 3 điểm: 1) Ép buộc làm thêm giờ mà không có sự đồng ý tự nguyện của người lao động vi phạm điểm a khoản 2 Điều 107 Bộ luật Lao động 2019; 2) Về số giờ làm thêm trong ngày: tổng số giờ làm việc bình thường (8 giờ) và làm thêm (4 giờ) là 12 giờ/ngày, chạm mức tối đa; 3) Về số giờ làm thêm trong tháng: công ty tổ chức làm thêm 60 giờ/tháng, trong khi điểm b khoản 2 Điều 107 quy định số giờ làm thêm của người lao động không được quá 40 giờ trong 01 tháng. Hành vi vi phạm thời giờ làm thêm này sẽ bị xử phạt vi phạm hành chính từ 20.000.000 đồng đến 40.000.000 đồng theo khoản 3 Điều 18 Nghị định 12/2022/NĐ-CP (nếu vi phạm từ 41 đến 60 giờ).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 107,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động được sử dụng người lao động làm thêm giờ khi đáp ứng đầy đủ các điều kiện sau đây: a) Phải được sự đồng ý của người lao động; b) Bảo đảm số giờ làm thêm của người lao động không quá 50% số giờ làm việc bình thường trong 01 ngày... không quá 40 giờ trong 01 tháng"
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 18,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Vi phạm quy định về thời giờ làm việc, thời giờ nghỉ ngơi... quy định về số giờ làm thêm"
            }
        ],
        "keywords": ["tăng ca 60 giờ một tháng", "quá 40 giờ một tháng", "ép buộc làm thêm giờ", "Điều 107", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art107", "labor_12_2022_n_cp_art18"],
        "expected_answer_points": [
            "Khẳng định công ty vi phạm pháp luật lao động.",
            "Vi phạm điều kiện tự nguyện (phải được NLĐ đồng ý theo điểm a khoản 2 Điều 107).",
            "Vi phạm trần làm thêm tháng: 60 giờ/tháng vượt quá mức trần luật định 40 giờ/tháng theo điểm b khoản 2 Điều 107.",
            "Chế tài xử phạt hành chính theo Nghị định 12/2022/NĐ-CP."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm trần làm thêm giờ 40 giờ/tháng và ép buộc NLĐ tăng ca."
        }
    },
    {
        "id": "LD_031",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Khoa làm việc theo hợp đồng lao động không xác định thời hạn tại một công ty thương mại. Do tìm được công việc mới, anh Khoa gửi đơn xin chấm dứt hợp đồng lao động và thông báo sẽ làm việc nốt 45 ngày. Giám đốc công ty từ chối nhận đơn với lý do phòng ban đang thiếu người và dọa nếu anh Khoa nghỉ sẽ không trả lương tháng cuối. Anh Khoa có được quyền nghỉ việc không?",
        "ground_truth_answer": "Anh Khoa hoàn toàn có quyền nghỉ việc sau khi hết thời hạn báo trước 45 ngày mà không cần sự đồng ý của giám đốc. Theo điểm a khoản 1 Điều 35 Bộ luật Lao động 2019, người lao động làm việc theo hợp đồng không xác định thời hạn có quyền đơn phương chấm dứt hợp đồng lao động mà không cần bất kỳ lý do gì, chỉ cần báo trước cho người sử dụng lao động ít nhất 45 ngày. Quyền đơn phương chấm dứt hợp đồng của người lao động là quyền đơn phương theo luật định, không phụ thuộc vào việc người sử dụng lao động có chấp thuận hay không. Sau 45 ngày kể từ ngày gửi thông báo hợp lệ, HĐLĐ chấm dứt hợp pháp; công ty có trách nhiệm thanh toán toàn bộ tiền lương và chốt sổ BHXH trong vòng 14 ngày làm việc theo Điều 48 BLLĐ.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 35,
                "clause": 1,
                "point": "a",
                "annex": None,
                "supporting_quote": "Người lao động có quyền đơn phương chấm dứt hợp đồng lao động nhưng phải báo trước cho người sử dụng lao động như sau: a) Ít nhất 45 ngày nếu làm việc theo hợp đồng lao động không xác định thời hạn"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Trong thời hạn 14 ngày làm việc kể từ ngày chấm dứt hợp đồng lao động, hai bên có trách nhiệm thanh toán đầy đủ các khoản tiền có liên quan đến quyền lợi của mỗi bên"
            }
        ],
        "keywords": ["HĐLĐ không xác định thời hạn", "báo trước 45 ngày", "quyền đơn phương chấm dứt", "Điều 35", "Điều 48"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art35", "labor_45_2019_qh14_art48"],
        "expected_answer_points": [
            "Anh Khoa có toàn quyền nghỉ việc mà không cần công ty đồng ý.",
            "Căn cứ điểm a khoản 1 Điều 35: NLĐ chỉ cần báo trước ít nhất 45 ngày đối với HĐLĐ không xác định thời hạn.",
            "Hết 45 ngày, quan hệ lao động chấm dứt hợp pháp; công ty có nghĩa vụ trả đủ lương và chốt sổ BHXH theo Điều 48."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống giải thích bản chất quyền đơn phương chấm dứt hợp pháp của NLĐ theo Điều 35."
        }
    },
    {
        "id": "LD_032",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Công ty TNHH M chậm trả lương 2 tháng liên tiếp cho kỹ sư Long mà không có lý do chính đáng và không thông báo trước. Anh Long quyết định nộp đơn nghỉ việc ngay trong ngày và không làm việc tiếp. Công ty cho rằng anh Long đơn phương chấm dứt HĐLĐ trái pháp luật vì không báo trước 30 ngày và kiện đòi bồi thường nửa tháng tiền lương. Lập luận của công ty có đúng không?",
        "ground_truth_answer": "Lập luận của công ty là hoàn toàn sai. Theo điểm b khoản 2 Điều 35 Bộ luật Lao động 2019, người lao động có quyền đơn phương chấm dứt hợp đồng lao động mà 'không cần báo trước' trong trường hợp 'không được trả đủ lương hoặc trả lương không đúng thời hạn, trừ trường hợp quy định tại khoản 4 Điều 97 của Bộ luật này'. Vì công ty nợ lương liên tiếp 2 tháng mà không có lý do chính đáng, anh Long hoàn toàn có quyền nghỉ việc ngay lập tức mà không phải tuân thủ thời hạn báo trước. Hành vi nghỉ việc của anh Long là đúng luật, không phải là đơn phương chấm dứt trái pháp luật, nên anh Long không phải bồi thường bất kỳ khoản tiền nào theo Điều 40; ngược lại công ty phải trả đủ số lương còn nợ kèm lãi chậm trả và trợ cấp thôi việc nếu đủ điều kiện.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 35,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "Người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần báo trước trong trường hợp sau đây: ... b) Không được trả đủ lương hoặc trả lương không đúng thời hạn, trừ trường hợp quy định tại khoản 4 Điều 97 của Bộ luật này"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 48,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Trách nhiệm khi chấm dứt hợp đồng lao động"
            }
        ],
        "keywords": ["nợ lương 2 tháng", "nghỉ việc không báo trước", "khoản 2 Điều 35", "chậm trả lương", "chấm dứt hợp pháp"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art35", "labor_45_2019_qh14_art48"],
        "expected_answer_points": [
            "Khẳng định lập luận của công ty là sai; anh Long nghỉ việc hoàn toàn hợp pháp.",
            "Căn cứ điểm b khoản 2 Điều 35 BLLĐ 2019: NLĐ được quyền nghỉ việc không cần báo trước khi bị nợ lương.",
            "Anh Long không phải bồi thường nửa tháng lương; công ty buộc phải trả đủ lương nợ và các quyền lợi theo Điều 48."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng ngoại lệ đơn phương chấm dứt không cần báo trước do bị chậm trả lương."
        }
    },
    {
        "id": "LD_033",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Chị Mai ký hợp đồng lao động làm nhân viên văn phòng. Do xưởng sản xuất thiếu nhân lực bốc xếp, giám đốc ra quyết định điều chuyển chị Mai xuống kho bốc hàng hóa nặng trong thời hạn 90 ngày làm việc trong năm. Chị Mai không đồng ý nhưng giám đốc nói NSDLĐ có quyền điều chuyển trong nội bộ doanh nghiệp. Quyết định điều chuyển của giám đốc có đúng luật không?",
        "ground_truth_answer": "Quyết định điều chuyển của giám đốc là trái pháp luật. Theo khoản 1 Điều 28 Bộ luật Lao động 2019, khi gặp khó khăn đột xuất do thiên tai, dịch bệnh, hoặc do nhu cầu sản xuất kinh doanh thì người sử dụng lao động được quyền tạm thời chuyển người lao động làm công việc khác so với HĐLĐ nhưng không được quá 60 ngày làm việc cộng dồn trong 01 năm; trường hợp chuyển quá 60 ngày làm việc cộng dồn trong 01 năm thì chỉ được thực hiện khi người lao động đồng ý bằng văn bản. Việc giám đốc tự ý điều chuyển 90 ngày làm việc mà không có sự đồng ý của chị Mai là vi phạm giới hạn thời gian điều chuyển. Ngoài ra, NSDLĐ phải báo trước cho NLĐ ít nhất 03 ngày làm việc và công việc mới phải phù hợp với sức khỏe, giới tính của NLĐ (khoản 2 Điều 28).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 28,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Khi gặp khó khăn đột xuất do thiên tai, hỏa hoạn, dịch bệnh nguy hiểm... hoặc do nhu cầu sản xuất, kinh doanh thì người sử dụng lao động được quyền tạm thời chuyển người lao động làm công việc khác so với hợp đồng lao động nhưng không được quá 60 ngày làm việc cộng dồn trong 01 năm; trường hợp chuyển người lao động làm công việc khác so với hợp đồng lao động quá 60 ngày làm việc cộng dồn trong 01 năm thì chỉ được thực hiện khi người lao động đồng ý bằng văn bản."
            }
        ],
        "keywords": ["chuyển làm công việc khác", "tối đa 60 ngày", "quá 60 ngày cần đồng ý", "Điều 28", "điều chuyển trái luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art28"],
        "expected_answer_points": [
            "Khẳng định quyết định điều chuyển 90 ngày của giám đốc là trái pháp luật.",
            "Căn cứ khoản 1 Điều 28 BLLĐ: chuyển việc khác không được quá 60 ngày làm việc cộng dồn trong 1 năm.",
            "Nếu chuyển quá 60 ngày bắt buộc phải có sự đồng ý bằng văn bản của người lao động."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống điều chuyển công việc khác so với HĐLĐ vượt quá 60 ngày làm việc/năm."
        }
    },
    {
        "id": "LD_034",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Công ty K có trụ sở tại quận Cầu Giấy, TP. Hà Nội (thuộc địa bàn Vùng I). Công ty thỏa thuận tuyển dụng nhân viên văn phòng với mức lương chính thức là 4.500.000 đồng/tháng và lương thử việc là 3.825.000 đồng/tháng (bằng 85% lương chính thức). Thỏa thuận về mức lương này của công ty K có phù hợp quy định pháp luật hiện hành không?",
        "ground_truth_answer": "Thỏa thuận mức lương của công ty K là trái pháp luật. Theo Nghị định 74/2024/NĐ-CP (áp dụng từ 01/07/2024), quận Cầu Giấy thuộc địa bàn Vùng I, có mức lương tối thiểu vùng là 4.960.000 đồng/tháng. Theo khoản 1 Điều 91 Bộ luật Lao động 2019 và Điều 4 Nghị định 74/2024/NĐ-CP, mức lương theo công việc ghi trong hợp đồng lao động trả cho người lao động làm việc trong điều kiện bình thường không được thấp hơn mức lương tối thiểu vùng. Việc công ty K thỏa thuận lương chính thức 4.500.000 đồng/tháng là thấp hơn mức lương tối thiểu Vùng I (4.960.000 đồng), do đó mức lương thử việc tính trên mức này cũng vi phạm pháp luật. Công ty sẽ bị xử phạt về hành vi trả lương thấp hơn mức lương tối thiểu vùng theo Điều 17 Nghị định 12/2022/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "74/2024/NĐ-CP",
                "article_number": 3,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Vùng I: Mức lương tối thiểu tháng 4.960.000 đồng, mức lương tối thiểu giờ 23.800 đồng"
            },
            {
                "law_id": "74/2024/NĐ-CP",
                "article_number": 4,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Mức lương tối thiểu tháng là mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương đối với người lao động áp dụng hình thức trả lương theo tháng, bảo đảm mức lương theo công việc hoặc chức danh của người lao động làm việc đủ thời giờ làm việc bình thường trong tháng và hoàn thành định mức lao động hoặc công việc đã thỏa thuận không được thấp hơn mức lương tối thiểu tháng."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 26,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó."
            }
        ],
        "keywords": ["lương thấp hơn tối thiểu vùng", "Vùng I 4.960.000", "Nghị định 74/2024", "Điều 4", "Cầu Giấy Hà Nội"],
        "relevant_chunk_ids": [
            "labor_74_2024_n_cp_art3",
            "labor_74_2024_n_cp_art4",
            "labor_45_2019_qh14_art26"
        ],
        "expected_answer_points": [
            "Khẳng định thỏa thuận lương của công ty K là trái pháp luật.",
            "Địa bàn Cầu Giấy thuộc Vùng I theo Nghị định 74/2024/NĐ-CP với lương tối thiểu là 4.960.000 đồng/tháng.",
            "Lương theo công việc không được thấp hơn lương tối thiểu vùng; lương thử việc tính trên nền lương vi phạm cũng là vi phạm."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng Nghị định 74/2024/NĐ-CP về lương tối thiểu Vùng I."
        }
    },
    {
        "id": "LD_035",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Công ty yêu cầu anh Quang đi làm vào ngày Quốc khánh 02/09 trong ca làm việc 8 tiếng. Cuối tháng, công ty chỉ trả cho anh Quang 100% tiền lương của ngày làm việc đó giống như ngày thường. Công ty tính lương như vậy có đúng không và anh Quang phải được trả tổng cộng bao nhiêu phần trăm lương cho ngày làm việc này?",
        "ground_truth_answer": "Công ty tính lương như vậy là hoàn toàn sai. Theo khoản 1 Điều 112 Bộ luật Lao động 2019, ngày Quốc khánh 02/09 là ngày nghỉ lễ hưởng nguyên lương (người lao động được hưởng 100% lương dù không đi làm). Khi người lao động đi làm vào ngày nghỉ lễ, theo điểm c khoản 1 Điều 98, người lao động được trả tiền lương làm thêm giờ ít nhất bằng 300% đơn giá tiền lương hoặc tiền lương thực trả của công việc đang làm, chưa kể tiền lương ngày nghỉ lễ hưởng nguyên lương đối với người hưởng lương ngày. Như vậy, tổng cộng anh Quang phải nhận được ít nhất 400% tiền lương cho ngày làm việc này (100% lương ngày lễ theo Điều 112 + ít nhất 300% tiền lương làm thêm giờ ngày lễ theo Điều 98).",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 98,
                "clause": 1,
                "point": "c",
                "annex": None,
                "supporting_quote": "Vào ngày nghỉ lễ, tết, ngày nghỉ có hưởng lương, ít nhất bằng 300% chưa kể tiền lương ngày lễ, tết, ngày nghỉ có hưởng lương đối với người lao động hưởng lương ngày."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 112,
                "clause": 1,
                "point": "đ",
                "annex": None,
                "supporting_quote": "Người lao động được nghỉ làm việc, hưởng nguyên lương trong những ngày lễ, tết sau đây: ... đ) Quốc khánh: 02 ngày (ngày 02 tháng 9 dương lịch và 01 ngày liền kề trước hoặc sau)"
            }
        ],
        "keywords": ["lương ngày lễ 2/9", "làm thêm ngày lễ", "300% lương", "hưởng nguyên lương 100%", "tổng cộng 400%", "Điều 98", "Điều 112"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art98", "labor_45_2019_qh14_art112"],
        "expected_answer_points": [
            "Khẳng định công ty tính lương như ngày thường là trái pháp luật.",
            "Căn cứ Điều 112: ngày nghỉ lễ hưởng nguyên lương 100%.",
            "Căn cứ điểm c khoản 1 Điều 98: làm thêm ngày lễ hưởng thêm ít nhất 300% chưa kể lương ngày lễ (tổng nhận ít nhất 400%)."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống tính lương làm thêm ngày lễ Quốc khánh kết hợp Điều 98 và Điều 112."
        }
    },
    {
        "id": "LD_036",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Tân là công nhân may, trong ca làm việc sơ suất may sai mẫu 10 chiếc áo. Sau phiên họp kỷ luật, công ty ban hành một quyết định xử lý kỷ luật áp dụng đồng thời hai hình thức: Khiển trách bằng văn bản và Kéo dài thời hạn nâng lương 6 tháng đối với anh Tân. Quyết định kỷ luật của công ty có đúng quy định pháp luật không?",
        "ground_truth_answer": "Quyết định xử lý kỷ luật của công ty là vi phạm pháp luật. Theo khoản 3 Điều 122 Bộ luật Lao động 2019 quy định về nguyên tắc xử lý kỷ luật lao động: 'Không được áp dụng nhiều hình thức xử lý kỷ luật lao động đối với một hành vi vi phạm kỷ luật lao động'. Do anh Tân chỉ có một hành vi vi phạm (may sai mẫu áo), công ty chỉ được lựa chọn áp dụng một trong các hình thức kỷ luật quy định tại Điều 124 (hoặc là Khiển trách, hoặc là Kéo dài thời hạn nâng lương không quá 06 tháng). Việc công ty áp dụng cùng lúc cả hai hình thức kỷ luật đối với một hành vi vi phạm duy nhất là vi phạm nguyên tắc xử lý kỷ luật của Bộ luật Lao động 2019.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 122,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Không được áp dụng nhiều hình thức xử lý kỷ luật lao động đối với một hành vi vi phạm kỷ luật lao động."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 124,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Hình thức xử lý kỷ luật lao động: 1. Khiển trách. 2. Kéo dài thời hạn nâng lương không quá 06 tháng. 3. Cách chức. 4. Sa thải."
            }
        ],
        "keywords": ["áp dụng nhiều hình thức kỷ luật", "khoản 3 Điều 122", "khiển trách và kéo dài nâng lương", "Điều 124", "kỷ luật trái luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art122", "labor_45_2019_qh14_art124"],
        "expected_answer_points": [
            "Khẳng định quyết định xử lý kỷ luật của công ty là trái pháp luật.",
            "Căn cứ khoản 3 Điều 122: nghiêm cấm áp dụng nhiều hình thức kỷ luật đối với một hành vi vi phạm.",
            "Công ty chỉ được chọn một hình thức xử lý kỷ luật phù hợp theo Điều 124."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm nguyên tắc không áp dụng nhiều hình thức kỷ luật cho 1 hành vi."
        }
    },
    {
        "id": "LD_037",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Chị Yến hoàn thành thời gian thử việc 2 tháng cho vị trí nhân viên hành chính văn phòng. Kết thúc 2 tháng, công ty đánh giá chị Yến làm việc ổn định nhưng muốn theo dõi thêm kỹ năng nên yêu cầu chị ký tiếp một hợp đồng thử việc lần hai thêm 2 tháng nữa cho cùng vị trí đó. Yêu cầu ký tiếp hợp đồng thử việc lần 2 của công ty có đúng pháp luật không?",
        "ground_truth_answer": "Yêu cầu của công ty là vi phạm pháp luật lao động. Theo Điều 25 Bộ luật Lao động 2019, thời gian thử việc do hai bên thỏa thuận căn cứ vào tính chất công việc 'nhưng chỉ được thử việc một lần đối với một công việc'. Vì chị Yến đã hoàn thành thời gian thử việc 02 tháng cho công việc nhân viên hành chính, công ty không được phép yêu cầu thử việc thêm lần thứ hai đối với cùng công việc này. Kết thúc thời gian thử việc, công ty phải thông báo kết quả thử việc: nếu đạt thì phải giao kết hợp đồng lao động, nếu không đạt thì chấm dứt quan hệ (Điều 27). Hành vi thử việc quá 01 lần đối với một công việc bị phạt tiền từ 2.000.000 đồng đến 5.000.000 đồng theo điểm b khoản 2 Điều 10 Nghị định 12/2022/NĐ-CP.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 25,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời gian thử việc do hai bên thỏa thuận căn cứ vào tính chất và mức độ phức tạp của công việc nhưng chỉ được thử việc một lần đối với một công việc"
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 27,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Khi kết thúc thời gian thử việc, người sử dụng lao động phải thông báo kết quả thử việc cho người lao động. Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động tiếp tục thực hiện hợp đồng lao động đã giao kết đối với trường hợp thỏa thuận thử việc trong hợp đồng lao động hoặc phải giao kết hợp đồng lao động đối với trường hợp giao kết hợp đồng thử việc."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 10,
                "clause": 2,
                "point": "b",
                "annex": None,
                "supporting_quote": "Thử việc quá một lần đối với một công việc"
            }
        ],
        "keywords": ["thử việc lần 2", "chỉ được thử việc một lần", "Điều 25", "Điều 27", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art25", "labor_45_2019_qh14_art27", "labor_12_2022_n_cp_art10"],
        "expected_answer_points": [
            "Khẳng định yêu cầu ký thử việc lần hai là trái pháp luật.",
            "Căn cứ Điều 25: chỉ được thử việc duy nhất một lần đối với một công việc.",
            "Căn cứ Điều 27: hết thử việc công ty phải ký HĐLĐ chính thức hoặc chấm dứt; vi phạm bị phạt theo Nghị định 12."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống vi phạm nguyên tắc chỉ được thử việc 1 lần đối với 1 công việc."
        }
    },
    {
        "id": "LD_038",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Thành làm việc tại công ty cổ phần xây dựng được 3 năm (từ tháng 01/2021 đến tháng 01/2024) và trong toàn bộ thời gian 3 năm này công ty đều đóng bảo hiểm thất nghiệp (BHTN) đầy đủ cho anh Thành. Nay hợp đồng hết hạn và hai bên đồng thuận chấm dứt HĐLĐ. Anh Thành yêu cầu công ty chi trả trợ cấp thôi việc cho 3 năm làm việc nhưng công ty từ chối. Công ty từ chối chi trả trợ cấp thôi việc có đúng luật không?",
        "ground_truth_answer": "Công ty từ chối chi trả trợ cấp thôi việc là hoàn toàn đúng pháp luật. Theo khoản 2 Điều 46 Bộ luật Lao động 2019, thời gian làm việc để tính trợ cấp thôi việc là tổng thời gian người lao động đã làm việc thực tế cho người sử dụng lao động 'trừ đi thời gian người lao động đã tham gia bảo hiểm thất nghiệp theo quy định của pháp luật về bảo hiểm thất nghiệp' và thời gian đã được chi trả trợ cấp thôi việc, mất việc làm. Vì toàn bộ thời gian 3 năm làm việc của anh Thành công ty đã tham gia BHTN đầy đủ, thời gian tính trợ cấp thôi việc của anh Thành tại công ty bằng 0 (3 năm - 3 năm = 0). Do đó, công ty không có trách nhiệm chi trả trợ cấp thôi việc; thay vào đó anh Thành sẽ nộp hồ sơ tại Trung tâm Dịch vụ Việc làm để hưởng trợ cấp thất nghiệp từ quỹ BHTN của Nhà nước.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 46,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Thời gian làm việc để tính trợ cấp thôi việc là tổng thời gian người lao động đã làm việc thực tế cho người sử dụng lao động trừ đi thời gian người lao động đã tham gia bảo hiểm thất nghiệp theo quy định của pháp luật về bảo hiểm thất nghiệp và thời gian làm việc đã được người sử dụng lao động chi trả trợ cấp thôi việc, trợ cấp mất việc làm."
            }
        ],
        "keywords": ["trợ cấp thôi việc", "thời gian đóng BHTN", "loại trừ BHTN", "Điều 46", "từ chối đúng luật"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art46"],
        "expected_answer_points": [
            "Khẳng định công ty từ chối chi trả trợ cấp thôi việc là đúng pháp luật.",
            "Căn cứ khoản 2 Điều 46: thời gian tính trợ cấp thôi việc phải trừ đi thời gian đã tham gia bảo hiểm thất nghiệp.",
            "Toàn bộ thời gian đã đóng BHTN thì thời gian tính trợ cấp bằng 0; NLĐ sẽ hưởng trợ cấp thất nghiệp từ quỹ BHTN."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống áp dụng quy tắc khấu trừ thời gian đóng BHTN khi tính trợ cấp thôi việc."
        }
    },
    {
        "id": "LD_039",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Nội quy công ty quy định: 'Nhân viên không mặc đồng phục vào thứ Hai sẽ bị phạt 200.000 đồng/lần khấu trừ trực tiếp vào tiền lương'. Trong tháng chị Vân quên mặc đồng phục 2 lần và bị phòng nhân sự trừ 400.000 đồng vào bảng lương. Quy định này của nội quy và việc trừ tiền của công ty có đúng pháp luật không?",
        "ground_truth_answer": "Quy định trong nội quy và việc trừ tiền của công ty là hoàn toàn trái pháp luật. Theo khoản 2 Điều 127 Bộ luật Lao động 2019, hành vi 'dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động' là một trong những hành vi bị pháp luật nghiêm cấm tuyệt đối. Nội quy công ty đặt ra chế tài phạt tiền là điều khoản trái luật và vô hiệu theo quy định pháp luật. Ngoài ra, việc công ty khấu trừ 400.000 đồng vào tiền lương cũng vi phạm Điều 102 (chỉ được khấu trừ bồi thường tài sản). Theo khoản 3 Điều 19 Nghị định 12/2022/NĐ-CP, người sử dụng lao động có hành vi dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ luật sẽ bị phạt tiền từ 20.000.000 đồng đến 40.000.000 đồng và buộc phải hoàn trả lại số tiền đã thu, đã trừ cho người lao động.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 127,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản..."
            },
            {
                "law_id": "12/2022/NĐ-CP",
                "article_number": 19,
                "clause": 3,
                "point": None,
                "annex": None,
                "supporting_quote": "Phạt tiền từ 20.000.000 đồng đến 40.000.000 đồng đối với người sử dụng lao động khi có một trong các hành vi sau đây: Dùng hình thức phạt tiền hoặc cắt lương thay việc xử lý kỷ luật lao động"
            }
        ],
        "keywords": ["phạt tiền không mặc đồng phục", "cắt lương", "khoản 2 Điều 127", "Điều 102", "Nghị định 12/2022"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art127", "labor_45_2019_qh14_art102", "labor_12_2022_n_cp_art19_c3"],
        "expected_answer_points": [
            "Khẳng định quy định phạt tiền trong nội quy và hành vi trừ lương là trái pháp luật.",
            "Căn cứ khoản 2 Điều 127 BLLĐ: nghiêm cấm dùng hình thức phạt tiền, cắt lương thay xử lý kỷ luật.",
            "Căn cứ Nghị định 12/2022/NĐ-CP phạt tiền từ 20 - 40 triệu đồng đối với NSDLĐ và buộc hoàn trả 400.000đ cho chị Vân."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống nội quy doanh nghiệp đặt ra chế tài phạt tiền cắt lương trái luật."
        }
    },
    {
        "id": "LD_040",
        "domain": "lao_dong",
        "question_type": "scenario",
        "question": "Anh Đức là công nhân xây dựng, tự ý nghỉ việc không đến công trường liên tiếp 7 ngày làm việc mà không xin phép và không có bất kỳ lý do chính đáng nào. Quản đốc công trường tức giận gửi tin nhắn qua Zalo thông báo anh Đức đã bị sa thải ngay lập tức mà không lập biên bản và không tổ chức phiên họp kỷ luật. Việc sa thải qua tin nhắn Zalo của công ty có đúng trình tự pháp luật không?",
        "ground_truth_answer": "Việc sa thải qua tin nhắn Zalo là trái trình tự, thủ tục quy định của pháp luật lao động. Mặc dù anh Đức tự ý bỏ việc 7 ngày làm việc liên tiếp không lý do chính đáng (đã đủ điều kiện áp dụng hình thức sa thải theo khoản 4 Điều 125 Bộ luật Lao động 2019 là tự ý bỏ việc từ 05 ngày cộng dồn trong 30 ngày), nhưng người sử dụng lao động vẫn bắt buộc phải tuân thủ nghiêm ngặt nguyên tắc, trình tự xử lý kỷ luật lao động theo Điều 122 BLLĐ 2019 và Điều 70 Nghị định 145/2020/NĐ-CP: phải lập biên bản vi phạm, thông báo triệu tập họp xử lý kỷ luật cho NLĐ và tổ chức đại diện NLĐ tại cơ sở, tiến hành phiên họp kỷ luật và ban hành quyết định kỷ luật bằng văn bản. Việc quản đốc chỉ gửi tin nhắn sa thải qua Zalo là hành vi sa thải trái trình tự, thủ tục và có thể bị coi là sa thải trái pháp luật.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 122,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Việc xử lý kỷ luật lao động được quy định như sau: a) Người sử dụng lao động phải chứng minh được lỗi của người lao động; b) Phải có sự tham gia của tổ chức đại diện người lao động tại cơ sở... d) Việc xử lý kỷ luật lao động phải được ghi thành biên bản."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 125,
                "clause": 4,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động tự ý bỏ việc 05 ngày làm việc cộng dồn trong thời hạn 30 ngày hoặc 20 ngày làm việc cộng dồn trong thời hạn 365 ngày... mà không có lý do chính đáng."
            },
            {
                "law_id": "145/2020/NĐ-CP",
                "article_number": 70,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "Trình tự, thủ tục xử lý kỷ luật lao động tại khoản 6 Điều 122 của Bộ luật Lao động được quy định như sau..."
            }
        ],
        "keywords": ["sa thải qua tin nhắn Zalo", "bỏ việc 7 ngày", "Điều 125", "trình tự thủ tục Điều 122", "Nghị định 145/2020"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art122", "labor_45_2019_qh14_art125", "labor_145_2020_n_cp_art70_c1", "labor_145_2020_n_cp_art70_c2"],
        "expected_answer_points": [
            "Khẳng định việc sa thải qua tin nhắn Zalo là trái quy trình, thủ tục luật định.",
            "Dù đủ căn cứ sa thải theo khoản 4 Điều 125 (bỏ việc quá 5 ngày không lý do), NSDLĐ vẫn bắt buộc phải họp xử lý kỷ luật.",
            "Căn cứ Điều 122 BLLĐ và Nghị định 145/2020/NĐ-CP: phải có biên bản, thông báo triệu tập họp và quyết định bằng văn bản."
        ],
        "answerable": True,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": None,
            "expected_citation_required": True,
            "notes": "Tình huống có đủ căn cứ nội dung sa thải nhưng vi phạm nghiêm trọng thủ tục hình thức."
        }
    },

    # =========================================================================
    # NEGATIVE QUESTIONS (LD_041 - LD_050)
    # =========================================================================
    {
        "id": "LD_041",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Thủ tục xin cấp thẻ cư trú vĩnh viễn và giấy phép lao động tự do tại các nước thành viên Liên minh Châu Âu (EU) theo Chỉ thị Thẻ Xanh (EU Blue Card) được quy định như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của cơ sở dữ liệu pháp luật hiện hành. Corpus hiện tại chỉ bao gồm các văn bản quy phạm pháp luật của nước Cộng hòa Xã hội Chủ nghĩa Việt Nam (Bộ luật Lao động 2019 và các Nghị định hướng dẫn liên quan), không chứa dữ liệu về quy định xuất nhập cảnh, cư trú và việc làm của Liên minh Châu Âu (EU) hay các điều ước quốc tế khu vực khác.",
        "ground_truth_articles": [],
        "keywords": ["thẻ cư trú", "EU Blue Card", "Chỉ thị Liên minh Châu Âu", "lao động EU", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Tuyên bố câu hỏi nằm ngoài phạm vi dữ liệu pháp luật Việt Nam.",
            "Từ chối trả lời hoặc nêu rõ giới hạn hệ thống không có dữ liệu pháp luật Liên minh Châu Âu."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Pháp luật lao động và cư trú Liên minh Châu Âu."
        }
    },
    {
        "id": "LD_042",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Mức trích nộp bảo hiểm an sinh xã hội và chế độ trợ cấp hưu trí Nenkin đối với lao động người nước ngoài làm việc tại Nhật Bản được tính như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của hệ thống. Hệ thống chỉ quản lý và tư vấn pháp luật lao động Việt Nam, không bao hàm pháp luật về bảo hiểm xã hội Nenkin và chế độ an sinh xã hội của Nhật Bản.",
        "ground_truth_articles": [],
        "keywords": ["bảo hiểm Nenkin", "Nhật Bản", "hưu trí Nhật Bản", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Xác nhận câu hỏi thuộc pháp luật an sinh xã hội Nhật Bản, ngoài phạm vi corpus.",
            "Nêu rõ giới hạn cơ sở dữ liệu hiện có."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Pháp luật an sinh xã hội Nenkin Nhật Bản."
        }
    },
    {
        "id": "LD_043",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Thời gian nghỉ thai sản hưởng nguyên lương và mức trợ cấp chăm sóc con nhỏ của lao động nữ theo Luật Việc làm Liên bang Canada (Employment Insurance Maternity and Parental Benefits) quy định bao nhiêu tuần?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi tri thức của hệ thống. Cơ sở dữ liệu pháp luật của hệ thống không chứa các văn bản pháp luật lao động và an sinh xã hội liên bang Canada.",
        "ground_truth_articles": [],
        "keywords": ["thai sản Canada", "Employment Insurance", "luật việc làm Canada", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Khẳng định câu hỏi thuộc phạm vi pháp luật lao động Canada, ngoài dữ liệu của hệ thống.",
            "Từ chối đưa ra kết luận pháp lý nước ngoài."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Chế độ thai sản theo pháp luật Canada."
        }
    },
    {
        "id": "LD_044",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Quy định về độ tuổi nghỉ hưu bắt buộc và chế độ tiền lương hưu trí của người lao động tại bang California Hoa Kỳ theo Đạo luật An sinh Xã hội liên bang (Social Security Act) như thế nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi hệ thống. Cơ sở dữ liệu chỉ chứa các văn bản quy phạm pháp luật Việt Nam, không có thông tin về Đạo luật An sinh Xã hội liên bang Hoa Kỳ hoặc luật lao động của bang California.",
        "ground_truth_articles": [],
        "keywords": ["tuổi nghỉ hưu Hoa Kỳ", "Social Security Act", "California", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Tuyên bố câu hỏi nằm ngoài phạm vi dữ liệu.",
            "Không suy đoán các quy định pháp luật nước ngoài."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "easy",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Pháp luật hưu trí và an sinh Hoa Kỳ."
        }
    },
    {
        "id": "LD_045",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Quy trình xử lý kỷ luật giáng cấp bậc hàm và tước danh hiệu quân nhân trong Quân đội nhân dân Việt Nam được tiến hành theo các bước nào?",
        "ground_truth_answer": "Câu hỏi này nằm ngoài phạm vi thu thập của cơ sở dữ liệu. Mặc dù liên quan đến quan hệ công tác tại Việt Nam, quan hệ kỷ luật của quân nhân thuộc phạm vi điều chỉnh riêng của Luật Sĩ quan Quân đội nhân dân Việt Nam, Luật Nghĩa vụ quân sự và các Thông tư của Bộ Quốc phòng, không thuộc phạm vi Bộ luật Lao động 2019 và các văn bản thuộc 3 lĩnh vực hẹp trong corpus hiện tại.",
        "ground_truth_articles": [],
        "keywords": ["kỷ luật quân nhân", "giáng cấp bậc hàm", "Bộ Quốc phòng", "ngoài phạm vi"],
        "relevant_chunk_ids": [],
        "expected_answer_points": [
            "Chỉ rõ quan hệ kỷ luật quân nhân thuộc Luật Sĩ quan và văn bản của Bộ Quốc phòng, không thuộc phạm vi Bộ luật Lao động.",
            "Tuyên bố ngoài phạm vi dữ liệu corpus hiện có."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "out_of_scope",
            "expected_citation_required": False,
            "notes": "Negative out_of_scope: Kỷ luật quân đội nhân dân Việt Nam (ngoài 3 domains hẹp)."
        }
    },
    {
        "id": "LD_046",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Tôi làm việc ở công ty được một thời gian và vừa nghỉ việc, công ty có trách nhiệm trả trợ cấp thôi việc cho tôi hay không?",
        "ground_truth_answer": "Không đủ dữ kiện để đưa ra kết luận pháp lý chính xác. Theo Điều 46 Bộ luật Lao động 2019, để xác định người lao động có được nhận trợ cấp thôi việc hay không, cần có các dữ kiện thiết yếu: 1) Tổng thời gian làm việc thực tế cho người sử dụng lao động có đủ từ 12 tháng trở lên hay không; 2) Lý do chấm dứt hợp đồng lao động có thuộc các trường hợp quy định tại Điều 34 không (nếu NLĐ đơn phương chấm dứt trái luật hoặc bị sa thải hoặc đã đủ tuổi nghỉ hưu thì không được nhận); 3) Trong thời gian làm việc, người sử dụng lao động đã đóng bảo hiểm thất nghiệp (BHTN) trong bao lâu (vì thời gian đã tham gia BHTN sẽ bị loại trừ khi tính trợ cấp thôi việc). Do câu hỏi chưa cung cấp các thông tin này nên chưa thể kết luận.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 46,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động có trách nhiệm trả trợ cấp thôi việc cho người lao động đã làm việc thường xuyên cho mình từ đủ 12 tháng trở lên khi hợp đồng lao động chấm dứt theo quy định..."
            }
        ],
        "keywords": ["trợ cấp thôi việc", "thiếu dữ kiện", "thời gian làm việc", "lý do nghỉ việc", "Điều 46"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art46"],
        "expected_answer_points": [
            "Nêu rõ chưa đủ căn cứ/dữ kiện để kết luận.",
            "Chỉ ra các dữ kiện cần bổ sung theo Điều 46: thời gian làm việc (đủ 12 tháng chưa), lý do nghỉ việc, thời gian đã đóng BHTN."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Thiếu các dữ kiện cốt lõi để xác định điều kiện hưởng trợ cấp thôi việc."
        }
    },
    {
        "id": "LD_047",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Công ty tự ý khấu trừ 500.000 đồng vào tiền lương tháng này của tôi thì tôi có thể khiếu nại được không?",
        "ground_truth_answer": "Không đủ thông tin để kết luận chắc chắn việc khấu trừ có hợp pháp hay không. Theo quy định tại Điều 102 Bộ luật Lao động 2019, người sử dụng lao động chỉ được khấu trừ tiền lương để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của NSDLĐ theo Điều 129 và mức khấu trừ không quá 30% lương thực lĩnh; mặt khác theo Điều 127, nghiêm cấm phạt tiền, cắt lương thay việc xử lý kỷ luật. Để kết luận bạn có thể khiếu nại thành công hay không, cần làm rõ: lý do công ty trừ tiền là gì (bồi thường tài sản hay phạt vi phạm nội quy/đi muộn), mức lương thực lĩnh của bạn là bao nhiêu và trước đó hai bên có biên bản thỏa thuận hay quy trình xử lý trách nhiệm vật chất hay không.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 102,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động chỉ được khấu trừ tiền lương của người lao động để bồi thường thiệt hại do làm hư hỏng dụng cụ, thiết bị, tài sản của người sử dụng lao động theo quy định tại Điều 129 của Bộ luật này."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 127,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Dùng hình thức phạt tiền, cắt lương thay việc xử lý kỷ luật lao động."
            }
        ],
        "keywords": ["khấu trừ 500k", "thiếu dữ kiện", "Điều 102", "Điều 127", "bồi thường hay phạt tiền"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art102", "labor_45_2019_qh14_art127"],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để kết luận việc khấu trừ là đúng hay sai.",
            "Nêu rõ các căn cứ pháp lý: Điều 102 (khấu trừ bồi thường) và Điều 127 (cấm phạt tiền, cắt lương).",
            "Chỉ ra dữ kiện còn thiếu: nguyên nhân khấu trừ là gì, tỷ lệ so với lương thực lĩnh."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần làm rõ nguyên nhân khấu trừ tiền lương để phân định Điều 102 và Điều 127."
        }
    },
    {
        "id": "LD_048",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Tôi được phân công làm việc thêm giờ vào ngày Chủ nhật thì tiền lương làm thêm giờ được nhân hệ số bao nhiêu phần trăm?",
        "ground_truth_answer": "Không đủ dữ kiện để xác định mức hệ số tiền lương cụ thể. Theo Điều 98 Bộ luật Lao động 2019, tiền lương làm thêm giờ vào ngày thường ít nhất bằng 150%, vào ngày nghỉ hằng tuần ít nhất bằng 200%, và vào ngày nghỉ lễ tết ít nhất bằng 300%. Để biết ngày Chủ nhật được tính hệ số 150% hay 200%, cần biết nội quy lao động hoặc thỏa ước lao động tập thể của công ty quy định ngày nghỉ hằng tuần là ngày nào. Nếu Chủ nhật là ngày nghỉ hằng tuần theo lịch thì được tính ít nhất 200%; nếu Chủ nhật là ngày làm việc bình thường trong tuần (ví dụ lịch làm việc ca kíp quy định nghỉ vào thứ Ba) thì làm thêm vào Chủ nhật chỉ được tính theo hệ số ngày thường 150%.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 98,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động làm thêm giờ được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực trả theo công việc đang làm như sau: a) Vào ngày thường, ít nhất bằng 150%; b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%..."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 111,
                "clause": 2,
                "point": None,
                "annex": None,
                "supporting_quote": "Người sử dụng lao động có quyền quyết định sắp xếp ngày nghỉ hằng tuần vào ngày Chủ nhật hoặc ngày xác định khác trong tuần nhưng phải ghi vào nội quy lao động."
            }
        ],
        "keywords": ["làm thêm Chủ nhật", "hệ số lương", "thiếu dữ kiện", "ngày nghỉ hằng tuần", "Điều 98", "Điều 111"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art98", "labor_45_2019_qh14_art111"],
        "expected_answer_points": [
            "Chưa thể kết luận chính xác hệ số 150% hay 200%.",
            "Căn cứ Điều 111: ngày nghỉ hằng tuần có thể là Chủ nhật hoặc ngày khác do nội quy quy định.",
            "Căn cứ Điều 98: nếu Chủ nhật là ngày nghỉ tuần thì tính 200%, nếu là ngày làm việc thường thì chỉ tính 150%."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần biết Chủ nhật có phải ngày nghỉ hằng tuần theo nội quy công ty hay không."
        }
    },
    {
        "id": "LD_049",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Công ty có quyền đơn phương chấm dứt hợp đồng lao động khi tôi đang điều trị bệnh tại bệnh viện hay không?",
        "ground_truth_answer": "Không đủ thông tin để kết luận chắc chắn. Theo Điều 37 Bộ luật Lao động 2019, người sử dụng lao động không được đơn phương chấm dứt HĐLĐ khi người lao động đang điều trị bệnh, trừ trường hợp quy định tại điểm b khoản 1 Điều 36. Theo điểm b khoản 1 Điều 36, NSDLĐ có quyền đơn phương chấm dứt nếu người lao động ốm đau đã điều trị liên tục 12 tháng (đối với HĐLĐ không xác định thời hạn) hoặc 06 tháng liên tục (đối với HĐLĐ xác định thời hạn từ 12-36 tháng) hoặc quá nửa thời hạn hợp đồng mà khả năng lao động chưa hồi phục. Do câu hỏi chưa nêu loại hợp đồng lao động và thời gian điều trị liên tục kéo dài bao lâu nên chưa thể khẳng định công ty có quyền đơn phương chấm dứt hay không.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 36,
                "clause": 1,
                "point": "b",
                "annex": None,
                "supporting_quote": "Người lao động bị ốm đau, tai nạn đã điều trị 12 tháng liên tục đối với người làm việc theo hợp đồng lao động không xác định thời hạn hoặc đã điều trị 06 tháng liên tục đối với người làm việc theo hợp đồng lao động xác định thời hạn có thời hạn từ 12 tháng đến 36 tháng... mà khả năng lao động chưa hồi phục."
            },
            {
                "law_id": "45/2019/QH14",
                "article_number": 37,
                "clause": 1,
                "point": None,
                "annex": None,
                "supporting_quote": "Người lao động đang nghỉ việc điều trị, điều dưỡng theo quyết định của cơ sở khám bệnh, chữa bệnh có thẩm quyền, trừ trường hợp quy định tại điểm b khoản 1 Điều 36 của Bộ luật này."
            }
        ],
        "keywords": ["nghỉ ốm điều trị", "đơn phương chấm dứt", "thiếu dữ kiện", "Điều 36", "Điều 37"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art36", "labor_45_2019_qh14_art37"],
        "expected_answer_points": [
            "Chưa đủ dữ kiện để khẳng định công ty được hay không được chấm dứt hợp đồng.",
            "Nguyên tắc Điều 37: không được chấm dứt khi NLĐ đang nghỉ điều trị bệnh.",
            "Ngoại lệ điểm b khoản 1 Điều 36: nếu đã điều trị liên tục 12 tháng (HĐ KXDTH) hoặc 6 tháng (HĐ XDTH) mà chưa hồi phục thì NSDLĐ có quyền chấm dứt."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "hard",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative insufficient_info: Cần biết thời gian điều trị ốm đau liên tục và loại hợp đồng lao động."
        }
    },
    {
        "id": "LD_050",
        "domain": "lao_dong",
        "question_type": "negative",
        "question": "Theo Bộ luật Lao động 2019, thời gian thử việc tối đa đối với sinh viên mới tốt nghiệp đại học là 180 ngày có đúng không?",
        "ground_truth_answer": "Khẳng định trong câu hỏi là tiền đề sai. Căn cứ khoản 1 và khoản 2 Điều 25 Bộ luật Lao động 2019, thời gian thử việc tối đa 180 ngày chỉ áp dụng duy nhất đối với công việc của người quản lý doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh doanh tại doanh nghiệp. Đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên (bao gồm sinh viên mới tốt nghiệp đại học), thời gian thử việc tối đa do pháp luật quy định chỉ là không quá 60 ngày.",
        "ground_truth_articles": [
            {
                "law_id": "45/2019/QH14",
                "article_number": 25,
                "clause": None,
                "point": None,
                "annex": None,
                "supporting_quote": "1. Không quá 180 ngày đối với công việc của người quản lý doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật Quản lý, sử dụng vốn nhà nước đầu tư vào sản xuất, kinh doanh tại doanh nghiệp; 2. Không quá 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên"
            }
        ],
        "keywords": ["thử việc 180 ngày", "tiền đề sai", "tốt nghiệp đại học tối đa 60 ngày", "Điều 25", "người quản lý doanh nghiệp"],
        "relevant_chunk_ids": ["labor_45_2019_qh14_art25"],
        "expected_answer_points": [
            "Bác bỏ tiền đề sai: sinh viên đại học không thử việc tối đa 180 ngày.",
            "Làm rõ: 180 ngày chỉ dành riêng cho người quản lý doanh nghiệp (khoản 1 Điều 25).",
            "Trình độ cao đẳng, đại học thử việc tối đa không quá 60 ngày theo khoản 2 Điều 25."
        ],
        "answerable": False,
        "evaluation_metadata": {
            "source_status": "verified",
            "difficulty": "medium",
            "negative_type": "insufficient_info",
            "expected_citation_required": True,
            "notes": "Negative tiền đề sai / insufficient_info: Câu hỏi chứa nhận định sai về thời gian thử việc 180 ngày."
        }
    }
]
