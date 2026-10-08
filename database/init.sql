-- ==============================================================================
-- DATABASE INITIALIZATION SCRIPT FOR VIETNAMESE LEGAL CHATBOT NCKH
-- Cấu trúc CSDL phân tách 2 phân hệ:
--   - NHÓM A: APPLICATION DATA (Dữ liệu ứng dụng & Vận hành)
--   - NHÓM B: RESEARCH & EVALUATION DATA (Số liệu thực nghiệm & Viết báo cáo NCKH)
-- ==============================================================================

-- Kích hoạt UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ==============================================================================
-- 🏛️ NHÓM A: APPLICATION DATA (DỮ LIỆU PHỤC VỤ VẬN HÀNH ỨNG DỤNG)
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- 1. Table: documents (Thực thể quản lý toàn diện các Văn bản Pháp luật gốc)
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    doc_code VARCHAR(100) UNIQUE NOT NULL,      -- VD: "45/2019/QH14", "145/2020/NĐ-CP", "27/2023/QH15"
    title TEXT NOT NULL,                        -- Tên văn bản luật đầy đủ
    domain VARCHAR(64) NOT NULL,                -- 'lao_dong', 'giao_duc', 'thue_tro'
    doc_type VARCHAR(64) NOT NULL,              -- 'Luật', 'Bộ luật', 'Nghị định', 'Thông tư', 'Quyết định'
    issuer VARCHAR(255),                        -- Cơ quan ban hành: 'Quốc hội', 'Chính phủ', 'Bộ GD&ĐT'...
    issue_date DATE,                            -- Ngày ban hành
    effective_date DATE,                        -- Ngày có hiệu lực
    status VARCHAR(32) DEFAULT 'valid',         -- 'valid' (còn hiệu lực), 'expired' (hết hiệu lực), 'partially_expired'
    file_path VARCHAR(512),                     -- Đường dẫn file thô (.docx, .html, .txt)
    file_size_bytes BIGINT DEFAULT 0,
    checksum_md5 VARCHAR(64),
    total_articles INT DEFAULT 0,               -- Tổng số điều luật được bóc tách
    total_chunks INT DEFAULT 0,                 -- Tổng số chunks được sinh ra và nạp vào Qdrant
    metadata JSONB DEFAULT '{}'::jsonb,         -- Lưu thông tin văn bản hướng dẫn, sửa đổi, bổ sung
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_documents_doc_code ON documents (doc_code);
CREATE INDEX IF NOT EXISTS idx_documents_domain ON documents (domain);
CREATE INDEX IF NOT EXISTS idx_documents_status ON documents (status);

-- ------------------------------------------------------------------------------
-- 2. Table: user_sessions (Quản lý các phiên hội thoại của người dùng)
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS user_sessions (
    id VARCHAR(64) PRIMARY KEY,                 -- UUID hoặc Session ID chuỗi từ frontend
    title VARCHAR(255) DEFAULT 'Cuộc hội thoại mới',
    domain VARCHAR(64) DEFAULT 'general',       -- Domain trọng tâm: 'lao_dong', 'giao_duc', 'thue_tro', 'general'
    total_messages INT DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_user_sessions_created_at ON user_sessions (created_at DESC);

-- ------------------------------------------------------------------------------
-- 3. Table: chat_history (Lịch sử từng lượt chat & Pipeline execution trace)
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS chat_history (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    session_id VARCHAR(64) REFERENCES user_sessions(id) ON DELETE CASCADE,
    user_query TEXT NOT NULL,
    rewritten_query TEXT,                       -- Câu hỏi sau khi Query Rewriter chuẩn hóa thuật ngữ luật
    bot_response TEXT NOT NULL,
    domain VARCHAR(64) DEFAULT 'general',
    -- Nguồn trích dẫn: Danh sách JSON [{document_id, doc_code, article_number, chunk_id, score, text}]
    retrieved_sources JSONB DEFAULT '[]'::jsonb, 
    pipeline_trace JSONB DEFAULT '{}'::jsonb,   -- Ghi lại Thought/Action/Observation của Agent
    latency_ms FLOAT DEFAULT 0.0,
    model_name VARCHAR(64) DEFAULT 'qwen/qwen3.8-27b',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_chat_history_session_id ON chat_history (session_id);
CREATE INDEX IF NOT EXISTS idx_chat_history_domain ON chat_history (domain);
CREATE INDEX IF NOT EXISTS idx_chat_history_created_at ON chat_history (created_at DESC);

-- ------------------------------------------------------------------------------
-- 4. Table: user_feedback (Phản hồi đánh giá chất lượng và kiểm tra ảo giác)
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS user_feedback (
    id SERIAL PRIMARY KEY,
    chat_id UUID REFERENCES chat_history(id) ON DELETE SET NULL,
    session_id VARCHAR(64) REFERENCES user_sessions(id) ON DELETE CASCADE,
    rating INT CHECK (rating >= 1 AND rating <= 5),
    is_accurate BOOLEAN DEFAULT TRUE,           -- Trích dẫn luật đúng hay ảo giác
    comment TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_user_feedback_chat_id ON user_feedback (chat_id);
CREATE INDEX IF NOT EXISTS idx_user_feedback_rating ON user_feedback (rating);


-- ==============================================================================
-- 📊 NHÓM B: RESEARCH & EVALUATION DATA (SỐ LIỆU THỰC NGHIỆM ĐỀ TÀI NCKH)
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- 5. Table: retrieval_logs (Ghi vết chi tiết từng kỹ thuật tìm kiếm để so sánh)
-- Phục vụ so sánh: Dense Vector vs BM25 Lexical vs Hybrid (RRF) vs Cross-Encoder Reranker
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS retrieval_logs (
    id SERIAL PRIMARY KEY,
    chat_id UUID REFERENCES chat_history(id) ON DELETE SET NULL,
    raw_query TEXT NOT NULL,                    -- Câu hỏi ban đầu từ người dùng
    rewritten_query TEXT,                       -- Câu hỏi sau khi mở rộng từ khóa luật
    domain VARCHAR(64),                         -- Domain nhận diện
    retrieval_mode VARCHAR(32) NOT NULL,        -- 'dense_bge_m3', 'lexical_bm25', 'hybrid_rrf', 'hybrid_rerank'
    top_k_requested INT DEFAULT 20,             -- Số lượng lấy ban đầu
    top_k_reranked INT DEFAULT 5,               -- Số lượng sau khi rerank
    
    -- Chi tiết danh sách chunks kèm điểm số từng phương pháp (phục vụ vẽ chart)
    retrieved_candidates JSONB DEFAULT '[]'::jsonb, -- Chunks thô + điểm Dense / BM25 / RRF
    reranked_results JSONB DEFAULT '[]'::jsonb,     -- Chunks sau khi Cross-Encoder chấm điểm
    
    -- Thống kê thời gian xử lý từng giai đoạn (Latency Breakdown)
    query_rewrite_time_ms FLOAT DEFAULT 0.0,
    dense_retrieval_time_ms FLOAT DEFAULT 0.0,
    bm25_retrieval_time_ms FLOAT DEFAULT 0.0,
    rrf_fusion_time_ms FLOAT DEFAULT 0.0,
    reranking_time_ms FLOAT DEFAULT 0.0,
    total_retrieval_time_ms FLOAT DEFAULT 0.0,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_retrieval_logs_mode ON retrieval_logs (retrieval_mode);
CREATE INDEX IF NOT EXISTS idx_retrieval_logs_domain ON retrieval_logs (domain);
CREATE INDEX IF NOT EXISTS idx_retrieval_logs_created_at ON retrieval_logs (created_at DESC);

-- ------------------------------------------------------------------------------
-- 6. Table: evaluation_logs (Lưu kết quả Benchmark 150 câu hỏi & RAGAS Metrics)
-- Phục vụ Ablation Study so sánh 4 mô hình: M1 (Base), M2 (RAG), M3 (SFT), M4 (SFT+RAG)
-- ------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS evaluation_logs (
    id SERIAL PRIMARY KEY,
    benchmark_id VARCHAR(64),                   -- ID câu hỏi trong benchmark_150_questions.json
    domain VARCHAR(64) NOT NULL,                -- 'lao_dong', 'giao_duc', 'thue_tro'
    experiment_config VARCHAR(64) NOT NULL,     -- 'M1_Base_SLM', 'M2_Standard_RAG', 'M3_SFT_SLM', 'M4_Hybrid_RAG_SFT'
    query_text TEXT NOT NULL,
    ground_truth_answer TEXT NOT NULL,          -- Câu trả lời mẫu có xác nhận của chuyên gia
    ground_truth_articles JSONB DEFAULT '[]'::jsonb, -- Danh sách Điều luật đúng làm chuẩn
    generated_answer TEXT NOT NULL,
    retrieved_chunks JSONB DEFAULT '[]'::jsonb,
    
    -- 1. Retrieval Performance Metrics (Tầng truy xuất)
    hit_at_1 FLOAT DEFAULT 0.0,
    hit_at_3 FLOAT DEFAULT 0.0,
    hit_at_5 FLOAT DEFAULT 0.0,
    mrr_at_5 FLOAT DEFAULT 0.0,
    ndcg_at_5 FLOAT DEFAULT 0.0,
    
    -- 2. RAGAS Generation Quality Metrics (Tầng sinh văn bản)
    faithfulness FLOAT DEFAULT 0.0,             -- Độ trung thực (tránh ảo giác)
    answer_relevance FLOAT DEFAULT 0.0,         -- Độ liên quan của câu trả lời
    context_recall FLOAT DEFAULT 0.0,           -- Tỷ lệ trích xuất đủ ngữ cảnh cần thiết
    context_precision FLOAT DEFAULT 0.0,        -- Tỷ lệ ngữ cảnh trích xuất đúng trọng tâm
    
    -- 3. Traditional NLP Metrics
    bleu_score FLOAT DEFAULT 0.0,
    rouge_l_score FLOAT DEFAULT 0.0,
    
    -- 4. Latency & Token Usage
    generation_time_ms FLOAT DEFAULT 0.0,
    total_time_ms FLOAT DEFAULT 0.0,
    prompt_tokens INT DEFAULT 0,
    completion_tokens INT DEFAULT 0,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_eval_logs_config ON evaluation_logs (experiment_config);
CREATE INDEX IF NOT EXISTS idx_eval_logs_domain ON evaluation_logs (domain);
CREATE INDEX IF NOT EXISTS idx_eval_logs_benchmark_id ON evaluation_logs (benchmark_id);
CREATE INDEX IF NOT EXISTS idx_eval_logs_created_at ON evaluation_logs (created_at DESC);
