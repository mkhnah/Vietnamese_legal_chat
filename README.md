# ⚖️ Vietnamese Legal Chat (LegalChat-NCKH)

> **Hệ thống Trợ lý ảo Tư vấn Pháp luật Việt Nam chuyên sâu sử dụng Structure-Aware Hybrid RAG kết hợp Fine-tuned Small Language Model (SLM 3B)**  
> *Đề tài Nghiên cứu Khoa học tập trung vào 3 lĩnh vực thiết yếu: **👔 Lao động** • **🎓 Giáo dục & Đại học** • **🏠 Quyền lợi Người Thuê Trọ**.*

---

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Qdrant-v1.9.0-D62246?style=for-the-badge&logo=qdrant&logoColor=white" alt="Qdrant"/>
  <img src="https://img.shields.io/badge/PostgreSQL-15-336791?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Redis-7-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis"/>
  <img src="https://img.shields.io/badge/Embedding-BAAI%2Fbge--m3-orange?style=for-the-badge" alt="BGE-M3"/>
  <img src="https://img.shields.io/badge/Reranker-bge--reranker--large-yellow?style=for-the-badge" alt="BGE-Reranker"/>
  <img src="https://img.shields.io/badge/Tests-Passing%20(63%2F63)-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests"/>
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"/>
</p>

---

## 📌 Mục lục

1. [Giới thiệu Tổng quan Dự án](#-1-giới-thiệu-tổng-quan-dự-án)
2. [Sơ đồ Kiến trúc & Luồng Hoạt động (Flowcharts)](#-2-sơ-đồ-kiến-trúc--luồng-hoạt-động-flowcharts)
   - [2.1 Sơ đồ Luồng Xử lý Truy vấn Đầu cuối (End-to-End System Flow)](#21-sơ-đồ-luồng-xử-lý-truy-vấn-đầu-cuối-end-to-end-system-flow)
   - [2.2 Sơ đồ Luồng Kỹ thuật Dữ liệu & Structure-Aware Chunking](#22-sơ-đồ-luồng-kỹ-thuật-dữ-liệu--structure-aware-chunking)
   - [2.3 Sơ đồ Luồng Đánh giá Nghiên cứu Khoa học & Benchmark](#23-sơ-đồ-luồng-đánh-giá-nghiên-cứu-khoa-học--benchmark)
3. [Điểm sáng Kỹ thuật & Đóng góp Nghiên cứu](#-3-điểm-sáng-kỹ-thuật--đóng-góp-nghiên-cứu)
4. [Dữ liệu Pháp luật & Kết quả Kiểm toán Thực nghiệm](#-4-dữ-liệu-pháp-luật--kết-quả-kiểm-toán-thực-nghiệm)
5. [Cấu trúc Thư mục Dự án](#-5-cấu-trúc-thư-mục-dự-án)
6. [Ngăn xếp Công nghệ (Tech Stack)](#-6-ngăn-xếp-công-nghệ-tech-stack)
7. [Hướng dẫn Cài đặt & Khởi chạy Nhanh](#-7-hướng-dẫn-cài-đặt--khởi-chạy-nhanh)
8. [Bộ Benchmark & Đánh giá Khoa học](#-8-bộ-benchmark--đánh-giá-khoa-học)
9. [Tuyên bố Miễn trừ Trách nhiệm & Bản quyền](#-9-tuyên-bố-miễn-trừ-trách-nhiệm--bản-quyền)

---

## 🎯 1. Giới thiệu Tổng quan Dự án

Trong bối cảnh văn bản quy phạm pháp luật Việt Nam có khối lượng đồ sộ, ngôn ngữ hành chính chuyên ngành phức tạp và thường xuyên sửa đổi, bổ sung, các đối tượng như **học sinh, sinh viên và người lao động trẻ** thường gặp khó khăn lớn khi tiếp cận và bảo vệ quyền lợi hợp pháp của mình.

Các mô hình ngôn ngữ lớn (LLMs) thương mại hiện nay khi áp dụng vào lĩnh vực pháp luật Việt Nam thường bộc lộ nhiều điểm hạn chế:
- **Ảo giác pháp lý (Legal Hallucination):** Tự bịa số hiệu Điều/Khoản hoặc nội dung không có thật.
- **Mất ngữ cảnh phân cấp (Hierarchy Loss):** Khi chia văn bản theo số ký tự cố định (fixed-size chunking), các Khoản/Điểm bị cắt rời khỏi tiêu đề Điều và tên Luật, dẫn đến việc diễn giải sai lệch.
- **Thiếu kiểm soát hiệu lực thời gian:** Áp dụng nhầm văn bản đã hết hiệu lực hoặc chưa có hiệu lực.
- **Chi phí hạ tầng cao:** Đòi hỏi GPU lớn, khó triển khai cục bộ (on-premise) tại các trường đại học hoặc cơ quan tư vấn công.

### 💡 Giải pháp Đề xuất của Đề tài

Hệ thống **Vietnamese Legal Chat (LegalChat-NCKH)** giải quyết triệt để các tồn tại trên thông qua:
1. **Structure-Aware Chunking (Phân đoạn bảo toàn cấu trúc):** Xây dựng bộ Parser bóc tách cây cú pháp pháp luật AST (Phần $\rightarrow$ Chương $\rightarrow$ Mục $\rightarrow$ Điều $\rightarrow$ Khoản $\rightarrow$ Điểm) và tự động tiêm siêu dữ liệu phân cấp (*Context Header Injection*) vào từng chunk. Đạt **100.0% Word Recall (Zero Structural Loss)** trên toàn bộ 1.502 Điều luật.
2. **Hybrid Retrieval & Cross-Encoder Reranking:** Kết hợp tìm kiếm ngữ nghĩa đa chiều (*Dense Vector* với `BAAI/bge-m3`) và tìm kiếm từ khóa chính xác (*Sparse Lexical* với BM25Okapi tiếng Việt), kết hợp qua thuật toán **Reciprocal Rank Fusion (RRF)** và tái định hạng chuyên sâu bằng **Cross-Encoder Reranker** (`BAAI/bge-reranker-large`).
3. **Fine-tuned Small Language Model (SLM 3B):** Tinh chỉnh mô hình tham số nhỏ (Llama-3.2-3B / Qwen2.5-3B) bằng kỹ thuật Unsloth QLoRA theo chuẩn văn phong tư vấn pháp luật 3 phần:  
   $$\text{[Kết luận trực tiếp]} \longrightarrow \text{[Căn cứ pháp lý trích dẫn Điều/Khoản]} \longrightarrow \text{[Khuyến nghị hành động thực tế]}$$
4. **3 Lĩnh vực Hẹp Phục vụ Đời sống & Học đường:**
   - 👔 **Luật Lao động (`labor`):** Hợp đồng lao động, thử việc, tiền lương, lương tối thiểu vùng theo NĐ 74/2024/NĐ-CP, bảo hiểm xã hội, kỷ luật lao động và chấm dứt HĐLĐ.
   - 🎓 **Luật Giáo dục & Đại học (`education`):** Quy chế đào tạo tín chỉ (TT 08/2021), chuẩn đầu ra, học bổng, chính sách học phí, miễn giảm học phí (NĐ 81/2021 & NĐ 97/2023), khen thưởng và kỷ luật sinh viên (TT 10/2016).
   - 🏠 **Quyền lợi Người Thuê Trọ (`housing`):** Hợp đồng thuê nhà ở theo Luật Nhà ở 2023 (hiệu lực từ 01/08/2024), đặt cọc thuê tài sản (BLDS 2015), định mức và cách tính giá điện sinh hoạt cho sinh viên/người thuê trọ (TT 25/2018/TT-BCT & QĐ 2699/QĐ-BCT).

---

## 🔄 2. Sơ đồ Kiến trúc & Luồng Hoạt động (Flowcharts)

### 2.1 Sơ đồ Luồng Xử lý Truy vấn Đầu cuối (End-to-End System Flow)

Sơ đồ mô tả quy trình tiếp nhận câu hỏi của người dùng, phân tích mở rộng truy vấn, tra cứu lai đa tầng (Hybrid Search), tinh lọc ngữ cảnh bằng Cross-Encoder, và điều phối mô hình SLM sinh câu trả lời có kiểm chứng nguồn gốc:

```mermaid
flowchart TD
    %% Styling
    classDef client fill:#EBF5FB,stroke:#2980B9,stroke-width:2px,color:#1B4F72;
    classDef api fill:#E8F8F5,stroke:#16A085,stroke-width:2px,color:#0E6251;
    classDef search fill:#FEF9E7,stroke:#F39C12,stroke-width:2px,color:#7D6608;
    classDef rank fill:#FDF2E9,stroke:#D35400,stroke-width:2px,color:#6E2C00;
    classDef llm fill:#F4ECF7,stroke:#8E44AD,stroke-width:2px,color:#512E5F;
    classDef db fill:#EAEDED,stroke:#7F8C8D,stroke-width:2px,color:#2C3E50;

    subgraph ClientLayer ["1. Tầng Giao diện Người dùng (Presentation Layer)"]
        UI["Streamlit UI (chat_interface.py)"]:::client
        Filter["Bộ lọc Lĩnh vực (Lao động | Giáo dục | Thuê trọ)"]:::client
    end

    subgraph APILayer ["2. Tầng Điều phối & Backend API (FastAPI & ReAct Agent)"]
        FastAPI["FastAPI REST Endpoints (/api/v1/chat)"]:::api
        QR["Query Rewriter & Legal Term Normalizer"]:::api
        Guardrail{"Kiểm tra An toàn\n& Phạm vi Pháp luật?"}:::api
        Reject["Từ chối lịch sự & Hướng dẫn tra cứu"]:::api
    end

    subgraph RetrievalLayer ["3. Tầng Tra cứu Lai (Hybrid Retrieval & RRF Fusion)"]
        BGE_Embed["Dense Embedding\nBAAI/bge-m3 (1024-dim)"]:::search
        Qdrant[("Qdrant Vector DB\n(Payload Filtering)")]:::db
        BM25["BM25 Lexical Search\n(PyVi Tokenizer tiếng Việt)"]:::search
        RRF["Reciprocal Rank Fusion (RRF)\nScore = 1/(60 + Rank_dense) + 1/(60 + Rank_bm25)"]:::search
    end

    subgraph RerankLayer ["4. Tầng Tái định hạng & Chọn lọc Ngữ cảnh"]
        CrossEncoder["Cross-Encoder Reranker\nBAAI/bge-reranker-large"]:::rank
        TopK["Top-K Chunks Tinh nhuệ\n(Đầy đủ Context Header & Trích dẫn)"]:::rank
    end

    subgraph GenerationLayer ["5. Tầng Suy luận & Sinh câu trả lời (Inference)"]
        PromptBuilder["Grounding Prompt Builder\n(Chống ảo giác + Ép trích dẫn nguồn)"]:::llm
        SLM["Fine-tuned SLM 3B (Llama-3.2 / Qwen-2.5)\nUnsloth SFT QLoRA"]:::llm
        StructuredAnswer["Câu trả lời Chuẩn 3 Phần:\n1. Kết luận\n2. Căn cứ pháp lý (Điều/Khoản)\n3. Khuyến nghị thực thi"]:::llm
    end

    subgraph StorageLayer ["6. Tầng Lưu trữ & Nhật ký Thực nghiệm"]
        Postgres[("PostgreSQL 15\n(Sessions, Chat History, Feedback)")]:::db
        EvalLogs[("Evaluation & Retrieval Logs\n(Phục vụ Báo cáo NCKH)")]:::db
    end

    %% Workflow connections
    UI --> |"Nhập câu hỏi tự nhiên"| Filter
    Filter --> |"Query + Domain Scope"| FastAPI
    FastAPI --> QR
    QR --> Guardrail
    Guardrail -- "Ngoài phạm vi / Câu hỏi bẫy" --> Reject
    Reject --> UI
    Guardrail -- "Hợp lệ" --> BGE_Embed & BM25
    BGE_Embed --> Qdrant
    Qdrant & BM25 --> |"Top-20 Dense + Top-20 Sparse"| RRF
    RRF --> |"Top-15 Candidates"| CrossEncoder
    CrossEncoder --> |"Chấm điểm tương đồng sâu"| TopK
    TopK --> PromptBuilder
    PromptBuilder --> SLM
    SLM --> StructuredAnswer
    StructuredAnswer --> UI
    StructuredAnswer -.-> Postgres
    TopK -.-> EvalLogs
```

---

### 2.2 Sơ đồ Luồng Kỹ thuật Dữ liệu & Structure-Aware Chunking

Sơ đồ thể hiện đường ống dữ liệu (Data Pipeline) từ văn bản pháp quy gốc chính thống, qua các bước làm sạch không mất mát, phân tích cú pháp phân cấp cây AST, đến thuật toán phân đoạn 4 cấp thích ứng context window:

```mermaid
flowchart TD
    classDef raw fill:#FDEDEC,stroke:#E74C3C,stroke-width:2px,color:#78281F;
    classDef parse fill:#E8F6F3,stroke:#1ABC9C,stroke-width:2px,color:#0B5345;
    classDef chunk fill:#FEFDE8,stroke:#F1C40F,stroke-width:2px,color:#7D6608;
    classDef output fill:#EBF5FB,stroke:#3498DB,stroke-width:2px,color:#1B4F72;

    subgraph Phase1 ["Giai đoạn 1: Thu thập Văn bản Gốc Chính thống"]
        RawDocs["15 Văn bản Pháp quy Cốt lõi (.txt / .docx)\n(vbpl.vn, chinhphu.vn)"]:::raw
        Manifest["manifest.csv\n(Mã băm SHA-256 + Metadata)"]:::raw
    end

    subgraph Phase2 ["Giai đoạn 2: Tiền xử lý & Bóc tách Cấu trúc AST"]
        Cleaner["Structure-Safe Noise Cleaner\n(Xóa tiêu ngữ, quốc hiệu, chữ ký hành chính)"]:::parse
        AuditCleaner["Kiểm toán Kép:\nNoise Precision = 100%\nNormative Recall = 100%"]:::parse
        ASTParser["Statutory Regex Engine (AST Parser)\nPhần -> Chương -> Mục -> Điều -> Khoản -> Điểm"]:::parse
        JSONL["parsed_legal_articles.jsonl\n(1.502 Điều luật hoàn chỉnh)"]:::parse
    end

    subgraph Phase3 ["Giai đoạn 3: Thuật toán Structure-Aware Chunking 4 Cấp"]
        HeaderInject["Context Header Injection\n[VĂN BẢN: ... | LĨNH VỰC: ... | CHƯƠNG: ... | ĐIỀU: ...]"]:::chunk
        TokenMeasure{"Đo Token BGE-M3\n(Đã gồm Header)\n<= 800 Tokens?"}:::chunk
        Level1["CẤP 1: article\n(Giữ nguyên trọn vẹn 100% Điều luật)"]:::chunk
        CheckClauses{"Điều có danh sách Khoản\n(clauses >= 90%)?"}:::chunk
        ClauseGroup["CẤP 2: clause_group\n(Gom nhóm các Khoản liền kề <= 800 tokens)"]:::chunk
        CheckPoints{"Khoản có danh sách Điểm\n(points a, b, c)?"}:::chunk
        PointGroup["CẤP 3: point_group\n(Nhân bản câu dẫn nhập clause_intro)"]:::chunk
        SentenceFallback["CẤP 4: sentence_fallback\n(Ngắt an toàn theo ranh giới câu/đoạn)"]:::chunk
    end

    subgraph Phase4 ["Giai đoạn 4: Đóng gói Single Source of Truth & Nạp Vector DB"]
        FinalChunks["legal_chunks.jsonl\n(1.802 Chunks chuẩn hóa | Word Recall = 100.0%)"]:::output
        QdrantIngest[("Qdrant Vector DB\n(Vectors 1024-dim + Metadata Payload)")]:::output
        BM25Index[("BM25 Inverted Index\n(Lưu trữ Tokenized Corpos)")]:::output
    end

    %% Data Pipeline Connections
    RawDocs --> Manifest
    RawDocs --> Cleaner
    Cleaner --> AuditCleaner
    AuditCleaner --> ASTParser
    ASTParser --> JSONL
    JSONL --> HeaderInject
    HeaderInject --> TokenMeasure
    TokenMeasure -- "Có (<= 800 tokens)" --> Level1
    TokenMeasure -- "Không (> 800 tokens)" --> CheckClauses
    CheckClauses -- "Có" --> ClauseGroup
    CheckClauses -- "Không / Khoản đơn lẻ > 800" --> CheckPoints
    CheckPoints -- "Có" --> PointGroup
    CheckPoints -- "Không" --> SentenceFallback
    Level1 & ClauseGroup & PointGroup & SentenceFallback --> FinalChunks
    FinalChunks --> QdrantIngest & BM25Index
```

---

### 2.3 Sơ đồ Luồng Đánh giá Nghiên cứu Khoa học & Benchmark

Quy trình đánh giá thực nghiệm định lượng toàn diện trên bộ **Benchmark 150 câu hỏi chuẩn hóa**:

```mermaid
flowchart LR
    classDef bench fill:#FADBD8,stroke:#E74C3C,stroke-width:2px,color:#641E16;
    classDef metric fill:#D5F5E3,stroke:#2ECC71,stroke-width:2px,color:#145A32;
    classDef model fill:#FCF3CF,stroke:#F1C40F,stroke-width:2px,color:#7D6608;
    classDef report fill:#E8E8E8,stroke:#34495E,stroke-width:2px,color:#1B2631;

    subgraph BenchmarkSet ["Bộ Benchmark 150 Câu hỏi Ground-Truth"]
        Q_Direct["60 Câu Tra cứu Trực tiếp\n(Direct Retrieval)"]:::bench
        Q_Scenario["60 Câu Tình huống Đa bước\n(Multi-hop Scenario)"]:::bench
        Q_Negative["30 Câu Bẫy / Ngoài phạm vi\n(Negative / Unanswerable)"]:::bench
    end

    subgraph RetrievalEval ["Đánh giá Hiệu năng Tra cứu (Retrieval Metrics)"]
        EvalRetrieval["Retrieval Evaluator\n- Hit@1, Hit@3, Hit@5\n- MRR@5 (Mean Reciprocal Rank)\n- NDCG@5 (Ranking Quality)"]:::metric
    end

    subgraph GenerationEval ["Đánh giá Chất lượng Sinh (RAGAS Framework)"]
        EvalRagas["RAGAS Metrics\n- Faithfulness (Độ trung thực, chống ảo giác)\n- Answer Relevance (Độ liên quan)\n- Context Precision (Độ chính xác ngữ cảnh)\n- Context Recall (Độ bao phủ căn cứ luật)"]:::metric
    end

    subgraph AblationMatrix ["Nghiên cứu Bóc tách Đối chứng (Ablation Study)"]
        M1["M1: Base SLM 3B (Zero-shot)"]:::model
        M2["M2: Base SLM + Basic RAG (Fixed-size)"]:::model
        M3["M3: SFT SLM 3B (Không RAG)"]:::model
        M4["M4: Proposed Method\n(Structure-Aware Hybrid RAG + SFT SLM)"]:::model
    end

    subgraph Publications ["Báo cáo Kết quả Khoa học"]
        Summary["Báo cáo Thực nghiệm Khoa học\n(docs/evaluation_results_summary.md)"]:::report
        Draft["Bản thảo Bài báo NCKH\n(docs/research_paper_draft.md)"]:::report
    end

    %% Connections
    Q_Direct & Q_Scenario & Q_Negative --> EvalRetrieval & EvalRagas
    EvalRetrieval & EvalRagas --> M1 & M2 & M3 & M4
    M1 & M2 & M3 & M4 --> Summary
    Summary --> Draft
```

---

## ✨ 3. Điểm sáng Kỹ thuật & Đóng góp Nghiên cứu

| Thành phần kỹ thuật | Phương pháp truyền thống | Phương pháp đề xuất trong Đề tài | Lợi ích khoa học & thực tiễn |
|:---|:---|:---|:---|
| **1. Làm sạch Dữ liệu** | Xóa regex thô hoặc dùng HTML parser dễ mất điều khoản. | **Structure-Safe Noise Cleaner** bảo toàn điều khoản thi hành, phụ lục và căn cứ pháp lý. | **100% Precision** loại bỏ nhiễu; **0% thất thoát** nội dung quy phạm. |
| **2. Bóc tách Văn bản** | Chia dòng thuần túy, mất quan hệ cha-con giữa các cấp. | **Statutory AST Parser** nhận diện 7 cấp: Phần, Chương, Mục, Điều, Khoản, Điểm, Phụ lục. | Bóc tách chính xác Điều trích dẫn sửa đổi (như Điều 219 BLLĐ) và Quy chế kèm theo. |
| **3. Chiến lược Phân đoạn** | Fixed-size chunking (cắt cứng 512 hoặc 1024 ký tự). | **Structure-Aware 4-Tier Chunking** kết hợp **Context Header Injection**. | **100.0% Word Recall**; chunks luôn mang đủ tên Luật, Chương, Điều; không bị cụt câu. |
| **4. Mô hình Tìm kiếm** | Chỉ dùng Vector search hoặc chỉ dùng từ khóa BM25. | **Hybrid Search (Dense BGE-M3 + BM25)** kết hợp **Reciprocal Rank Fusion (RRF)**. | Bắt trọn cả ngữ nghĩa tự nhiên đời thường lẫn số hiệu văn bản chính xác tuyệt đối. |
| **5. Tinh lọc Ngữ cảnh** | Lấy thẳng Top-K từ vector search đưa vào Prompt. | **Cross-Encoder Reranker (`bge-reranker-large`)** tái định hạng sâu. | Giảm thiểu nhiễu ngữ cảnh, tăng tỷ lệ xuất hiện căn cứ đúng lên đầu danh sách. |
| **6. Khả năng Sinh văn bản** | Dùng LLM đóng phí cao hoặc SLM gốc trả lời lan man. | **SFT SLM 3B (Unsloth QLoRA)** tinh chỉnh cấu trúc chuẩn 3 phần của luật sư. | Phản hồi súc tích, tuân thủ chặt chẽ căn cứ pháp lý, chi phí vận hành siêu thấp. |
| **7. Đánh giá Nghiệm thu** | Test thủ công vài chục câu ngẫu nhiên. | **Benchmark 150 câu hỏi Ground-Truth** chuẩn hóa JSON Schema, kèm rubric và audit pháp lý. | Tái lập thực nghiệm độc lập (Reproducibility) đạt chuẩn công bố khoa học. |

---

## 📊 4. Dữ liệu Pháp luật & Kết quả Kiểm toán Thực nghiệm

### 4.1 Danh mục 15 Văn bản Pháp luật Cốt lõi (Corpus Scoping)

Dữ liệu được thu thập từ Cổng thông tin điện tử Văn bản Quy phạm Pháp luật (`vbpl.vn`) và Cổng Thông tin Chính phủ (`chinhphu.vn`), thẩm định tại mốc thời gian phục vụ nghiên cứu:

| STT | Mã định danh văn bản | Số hiệu văn bản | Tên văn bản quy phạm pháp luật | Lĩnh vực | Tình trạng hiệu lực |
|:---:|:---|:---|:---|:---:|:---:|
| 1 | `BLLD_45_2019_QH14` | 45/2019/QH14 | Bộ luật Lao động 2019 | 👔 `labor` | Còn hiệu lực |
| 2 | `ND_145_2020_ND_CP` | 145/2020/NĐ-CP | Quy định chi tiết một số điều của Bộ luật Lao động | 👔 `labor` | Còn hiệu lực |
| 3 | `ND_12_2022_ND_CP` | 12/2022/NĐ-CP | Xử phạt vi phạm hành chính trong lĩnh vực lao động, BHXH | 👔 `labor` | Còn hiệu lực |
| 4 | `ND_74_2024_ND_CP` | 74/2024/NĐ-CP | Quy định mức lương tối thiểu đối với người lao động (mới nhất) | 👔 `labor` | Còn hiệu lực |
| 5 | `ND_38_2022_ND_CP` | 38/2022/NĐ-CP | Quy định mức lương tối thiểu (văn bản đối chiếu lịch sử) | 👔 `labor` | Hết hiệu lực |
| 6 | `LUAT_43_2019_QH14` | 43/2019/QH14 | Luật Giáo dục 2019 | 🎓 `education` | Còn hiệu lực |
| 7 | `LUAT_34_2018_QH14` | 34/2018/QH14 | Luật Giáo dục đại học (sửa đổi, bổ sung 2018) | 🎓 `education` | Còn hiệu lực |
| 8 | `TT_08_2021_TT_BGDDT`| 08/2021/TT-BGDĐT | Quy chế đào tạo trình độ đại học | 🎓 `education` | Còn hiệu lực |
| 9 | `TT_10_2016_TT_BGDDT`| 10/2016/TT-BGDĐT | Quy chế công tác học sinh, sinh viên trong cơ sở giáo dục đại học | 🎓 `education` | Còn hiệu lực |
| 10 | `ND_81_2021_ND_CP` | 81/2021/NĐ-CP | Cơ chế thu, quản lý học phí và chính sách miễn, giảm học phí | 🎓 `education` | Đã sửa đổi |
| 11 | `ND_97_2023_ND_CP` | 97/2023/NĐ-CP | Sửa đổi, bổ sung một số điều của Nghị định 81/2021/NĐ-CP | 🎓 `education` | Còn hiệu lực |
| 12 | `BLDS_91_2015_QH13` | 91/2015/QH13 | Bộ luật Dân sự 2015 (Các quy định về Thuê tài sản & Đặt cọc) | 🏠 `housing` | Còn hiệu lực |
| 13 | `LUAT_27_2023_QH15` | 27/2023/QH15 | Luật Nhà ở 2023 (Chương Hợp đồng thuê nhà ở - có hiệu lực 01/08/2024)| 🏠 `housing` | Còn hiệu lực |
| 14 | `TT_25_2018_TT_BCT` | 25/2018/TT-BCT | Quy định về thực hiện giá bán điện cho người thuê trọ | 🏠 `housing` | Còn hiệu lực |
| 15 | `QD_2699_QD_BCT` | 2699/QĐ-BCT | Quy định về giá bán điện sinh hoạt mới nhất | 🏠 `housing` | Còn hiệu lực |

---

### 4.2 Thống kê Bóc tách Cấu trúc & Phân đoạn Chunks

| Chỉ số định lượng | Kết quả thực nghiệm | Đánh giá / Ghi chú |
|:---|:---:|:---|
| **Tổng số Văn bản pháp luật** | **15 văn bản** | Thu thập chính quy, có mã băm SHA-256 truy vết |
| **Cấu trúc Phần / Chương / Mục** | **8 Phần • 98 Chương • 137 Mục** | Bảo toàn trọn vẹn trong cây AST |
| **Tổng số Điều luật bóc tách** | **1.502 Điều** (1.461 Điều thân + 41 Điều Phụ lục/Quy chế) | Tỷ lệ bao phủ đạt **100.0%** (0 thiếu, 0 thừa) |
| **Tổng số Khoản / Điểm** | **4.309 Khoản • 2.693 Điểm** | Nhận diện đệ quy |
| **Tổng số Chunks sinh ra** | **1.802 Chunks** | Hệ số mở rộng trung bình 1.20 chunks/Điều |
| **Tỷ lệ Bảo toàn Từ vựng (Word Recall)** | **100.0%** (Zero Loss) | Tuyệt đối không thất thoát ký tự quy phạm |
| **Phân bố Cấp 1 (article)** | **1.404 chunks** (77.91%) | Điều luật vừa và nhỏ giữ nguyên toàn vẹn |
| **Phân bố Cấp 2 (clause_group)** | **300 chunks** (16.65%) | Gom nhóm các Khoản liên kết chặt chẽ |
| **Phân bố Cấp 3 (point_group)** | **85 chunks** (4.72%) | Khoản dài chia theo Điểm kèm `clause_intro` |
| **Phân bố Cấp 4 (sentence_fallback)**| **13 chunks** (0.72%) | Ngắt an toàn theo ranh giới câu |
| **Độ dài Token trung bình (BGE-M3)** | **~385 tokens** | Phù hợp tối ưu vùng biểu diễn ngữ nghĩa của Dense Vector |

---

## 🗂️ 5. Cấu trúc Thư mục Dự án

```text
Vietnamese_legal_chat/
├── .env.template                       # File mẫu cấu hình biến môi trường toàn hệ thống
├── README.md                           # Tài liệu tổng quan dự án & hướng dẫn tái lập
├── TODO.md                             # Checklist tiến độ 45 tiểu tác vụ NCKH
├── implementation_plan.md              # Kế hoạch chi tiết 10 giai đoạn triển khai
│
├── data_pipeline/                      # ĐƯỜNG ỐNG XỬ LÝ DỮ LIỆU PHÁP LUẬT
│   ├── data/
│   │   ├── 01_raw/                     # Văn bản thô (.txt) kèm manifest.csv
│   │   ├── 02_cleaned/                 # Dữ liệu sạch JSON AST & parsed_legal_articles.jsonl
│   │   ├── 03_chunks/                  # Tập chunks chuẩn hóa (legal_chunks.jsonl)
│   │   └── law_metadata.json           # Catalog 15 văn bản pháp luật thẩm định
│   ├── utils/
│   │   ├── clean_legal_noise.py        # Module làm sạch nhiễu hành chính bảo toàn quy phạm
│   │   ├── clean_and_parse_laws.py     # Parser bóc tách phân cấp Phần-Chương-Điều-Khoản
│   │   ├── export_jsonl.py             # Xuất dữ liệu Điều luật AST sang JSONL
│   │   ├── validate_coverage.py        # Kiểm toán đối soát độ bao phủ Điều luật
│   │   ├── structure_aware_chunker.py  # Thuật toán tiêm Header & Sub-article Splitter 4 cấp
│   │   └── export_chunks.py            # Đóng gói và xuất legal_chunks.jsonl
│   └── requirements.txt
│
├── database/                           # HẠ TẦNG CƠ SỞ DỮ LIỆU & STORAGE
│   ├── docker-compose.yml              # Dịch vụ Qdrant Vector DB, PostgreSQL 15, Redis 7
│   └── init.sql                        # Schema 6 bảng (Lịch sử chat, phản hồi, retrieval & eval logs)
│
├── backend/                            # DỊCH VỤ FASTAPI & HYBRID RAG ENGINE
│   ├── src/
│   │   ├── config.py                   # Quản lý cấu hình tập trung qua Pydantic Settings
│   │   ├── splitter.py                 # Tái sử dụng logic chunking cho Backend
│   │   ├── vectorize.py                # Quản lý Index & Payload trên Qdrant
│   │   ├── search.py                   # Dense Search, BM25 Lexical & RRF Fusion
│   │   ├── rerank.py                   # Tái định hạng với Cross-Encoder BGE-Reranker-Large
│   │   ├── query_rewriter.py           # Chuẩn hóa ngôn ngữ đời thường sang thuật ngữ luật
│   │   ├── legal_tools.py              # Công cụ tra cứu và kiểm tra hiệu lực văn bản
│   │   ├── agent.py                    # ReAct Agent vòng lặp Thought-Action-Observation
│   │   └── app.py                      # FastAPI REST API (/api/v1/chat, /health, /search)
│   └── requirements.txt
│
├── frontend/                           # GIAO DIỆN NGƯỜI DÙNG STREAMLIT
│   ├── chat_interface.py               # Giao diện chat trực quan, lọc lĩnh vực & xem trích dẫn
│   └── requirements.txt
│
├── llm_finetuning_serving/             # HUẤN LUYỆN SLM 3B & SERVING MÔ HÌNH
│   ├── data_processing/
│   │   ├── create_sft_dataset.py       # Script sinh dữ liệu SFT chuẩn cấu trúc 3 phần
│   │   ├── sft_train.jsonl             # Tập huấn luyện SFT (~2.200 mẫu)
│   │   └── sft_val.jsonl               # Tập kiểm thử SFT (~300 mẫu)
│   ├── finetune/
│   │   └── train_llama.py              # Huấn luyện LoRA/QLoRA với Unsloth
│   └── serving/
│       └── serve_model.py              # Phục vụ mô hình sau fine-tune qua vLLM/FastAPI
│
├── tests/                              # KIỂM THỬ TỰ ĐỘNG & BENCHMARK
│   ├── benchmarks/
│   │   ├── benchmark_150_questions.json# 150 câu hỏi benchmark chuẩn kèm Ground-Truth
│   │   ├── benchmark_question.schema.json # JSON Schema kiểm định tính hợp lệ benchmark
│   │   ├── audit_benchmark_150.py      # Script audit đối soát trích dẫn pháp lý 150 câu
│   │   └── data_labor.py, data_education.py, data_housing.py
│   ├── test_benchmark_schema.py        # Test kiểm định toàn diện schema benchmark (40 tests)
│   ├── test_context_header_injection.py# Test tiêm header ngữ cảnh (15 tests)
│   ├── test_sub_article_splitter.py    # Test thuật toán phân đoạn 4 cấp (9 tests)
│   ├── test_export_chunks.py           # Test xuất file chunks chuẩn (9 tests)
│   ├── test_noise_cleaning.py          # Test độ chính xác bộ lọc nhiễu
│   ├── test_statutory_parser.py        # Test bộ phân tích cú pháp AST
│   └── test_database_health.py         # Test kết nối và schema 6 bảng database
│
└── docs/                               # TÀI LIỆU HỌC THUẬT & BÁO CÁO KIỂM TOÁN
    ├── law_metadata_catalog.md         # Bảng thông tin 15 văn bản pháp luật chính thống
    ├── statutory_parsing_audit_report.md # Báo cáo kiểm toán cây phân cấp AST
    ├── chunking_validation_report.md   # Báo cáo kiểm toán Word Recall và phân bố chunks
    ├── benchmark_150_legal_audit_report.md # Báo cáo kiểm toán pháp lý 150 câu benchmark
    └── research_paper_draft.md         # Bản thảo Báo cáo Nghiên cứu Khoa học
```

---

## 🛠️ 6. Ngăn xếp Công nghệ (Tech Stack)

| Hạng mục | Công nghệ / Thư viện | Phiên bản | Mục đích & Vai trò trong Hệ thống |
|:---|:---|:---:|:---|
| **Ngôn ngữ lập trình** | **Python** | `3.10` / `3.11` | Ngôn ngữ nền tảng xuyên suốt hệ thống |
| **Backend API** | **FastAPI** | `^0.110.0` | Xây dựng REST API bất đồng bộ tốc độ cao, Swagger docs |
| **Frontend UI** | **Streamlit** | `^1.32.0` | Giao diện Chatbot tương tác, lọc lĩnh vực, mở Accordion trích dẫn |
| **Vector Database** | **Qdrant** | `v1.9.0` | Lưu trữ dense vector nhúng, hỗ trợ payload indexing & filtering |
| **Relational Database** | **PostgreSQL** | `15-alpine` | Quản lý phiên chat, lịch sử hội thoại, feedback người dùng & logs NCKH |
| **Caching / Broker** | **Redis** | `7-alpine` | Lưu session, cache truy vấn lặp lại và hỗ trợ rate-limiting |
| **Embedding Model** | **`BAAI/bge-m3`** | HuggingFace | Mô hình nhúng đa ngôn ngữ mạnh mẽ (1024-dim, context 8.192 tokens) |
| **Lexical Search** | **BM25Okapi + PyVi** | `rank-bm25` | Tìm kiếm từ khóa chính xác hỗ trợ tiếng Việt có dấu |
| **Reranker Model** | **`BAAI/bge-reranker-large`** | HuggingFace | Cross-Encoder tái định hạng ngữ nghĩa chuyên sâu |
| **Fine-tuning Framework**| **Unsloth (QLoRA)** | Latest | Huấn luyện mô hình SLM 3B tiết kiệm VRAM gấp 2-5 lần |
| **Small Language Models**| **Llama-3.2-3B / Qwen2.5-3B** | Instruct | Mô hình ngôn ngữ kích thước nhỏ tối ưu cho suy luận nhanh |
| **Cloud Inference Backup**| **Groq / OpenAI API** | Llama-3.1-8B | Phương án Cloud API dự phòng tốc độ siêu nhanh khi không có GPU rời |
| **Đánh giá & Benchmark**| **RAGAS & PyTest** | `pytest 8.x` | Bộ công cụ đánh giá độ trung thực, độ liên quan và kiểm thử tự động |
| **Đóng gói Môi trường** | **Docker & Docker Compose** | `3.8` | Đóng gói và triển khai hạ tầng database đồng nhất |

---

## 🚀 7. Hướng dẫn Cài đặt & Khởi chạy Nhanh

### 7.1 Yêu cầu Tiên quyết
- **Hệ điều hành:** Linux (Ubuntu 20.04+), macOS (Apple Silicon / Intel) hoặc Windows (WSL2).
- **Phần mềm:** Python `>= 3.10`, Docker `>= 24.0`, Docker Compose `>= 2.20`.
- **Phần cứng khuyến nghị:** 
  - RAM $\ge$ 16 GB.
  - (Tùy chọn) GPU NVIDIA $\ge$ 8GB VRAM (nếu muốn chạy Embedding và Fine-tune SLM cục bộ). Nếu không có GPU rời, hệ thống hỗ trợ suy luận qua CPU hoặc kết nối **Groq Cloud API miễn phí**.

---

### 7.2 Bước 1: Clone Repository & Thiết lập Môi trường

```bash
# 1. Clone repository
git clone https://github.com/gioanbosco1205/Vietnamese_legal_chat.git
cd Vietnamese_legal_chat

# 2. Khởi tạo môi trường ảo Python
python3 -m venv venv
source venv/bin/activate  # Trên Windows: venv\Scripts\activate

# 3. Cài đặt dependencies cho backend và pipeline
pip install --upgrade pip
pip install -r backend/requirements.txt
pip install -r data_pipeline/requirements.txt
pip install -r tests/requirements.txt
```

---

### 7.3 Bước 2: Thiết lập File Biến Môi trường `.env`

Sao chép từ template mẫu và điền thông tin phù hợp:

```bash
cp .env.template .env
```

> **Ghi chú về LLM Serving:**  
> Nếu bạn muốn trải nghiệm ngay mà không cần tải mô hình nặng về máy, bạn có thể đăng ký tài khoản miễn phí tại [Groq Cloud Console](https://console.groq.com/keys) và cập nhật vào file `.env`:
> ```ini
> LLM_PROVIDER=groq
> OPENAI_API_KEY=gsk_your_groq_api_key_here
> OPENAI_BASE_URL=https://api.groq.com/openai/v1
> OPENAI_MODEL_NAME=llama-3.1-8b-instant
> ```

---

### 7.4 Bước 3: Khởi chạy Hạ tầng Cơ sở Dữ liệu (Docker Compose)

Khởi động đồng thời **Qdrant Vector DB**, **PostgreSQL 15** và **Redis 7**:

```bash
cd database
docker compose up -d

# Kiểm tra trạng thái hoạt động của các containers
docker compose ps
```

Kiểm tra kết nối và cấu trúc 6 bảng dữ liệu đã được tạo tự động:
```bash
# Kiểm tra bảng trong PostgreSQL
psql -h localhost -U legal_admin -d legal_nckh_db -c "\dt"
```

---

### 7.5 Bước 4: Chạy Đường ống Dữ liệu & Đóng gói Chunks

Nếu muốn tái tạo lại toàn bộ quá trình tiền xử lý, bóc tách AST và phân đoạn:

```bash
# 1. Làm sạch nhiễu hành chính bảo toàn nội dung quy phạm
python3 data_pipeline/utils/clean_legal_noise.py

# 2. Bóc tách cây cú pháp AST Phần-Chương-Điều-Khoản
python3 data_pipeline/utils/clean_and_parse_laws.py

# 3. Xuất file parsed_legal_articles.jsonl
python3 data_pipeline/utils/export_jsonl.py

# 4. Kiểm toán độ bao phủ Điều luật (Coverage Check)
python3 data_pipeline/utils/validate_coverage.py

# 5. Phân đoạn Structure-Aware và xuất legal_chunks.jsonl
python3 data_pipeline/utils/export_chunks.py
```

---

### 7.6 Bước 5: Chạy Kiểm thử Tự động (PyTest Suite)

Hệ thống đi kèm bộ kiểm thử tự động toàn diện đảm bảo tính đúng đắn của mọi thuật toán cốt lõi:

```bash
# Chạy toàn bộ 63 test cases chuẩn hóa
pytest tests/test_benchmark_schema.py \
       tests/test_context_header_injection.py \
       tests/test_sub_article_splitter.py \
       tests/test_export_chunks.py -v
```

Kết quả kiểm thử kỳ vọng:
```text
============================== 63 passed in 7.37s ==============================
```

---

### 7.7 Bước 6: Khởi chạy Ứng dụng Backend & Frontend

#### Khởi chạy Backend API (FastAPI)
```bash
cd backend
uvicorn src.app:app --host 0.0.0.0 --port 8000 --reload
```
*Tài liệu Swagger API tự động xem tại:* `http://localhost:8000/docs`

#### Khởi chạy Giao diện Người dùng (Streamlit)
Mở một terminal mới:
```bash
source venv/bin/activate
streamlit run frontend/chat_interface.py
```
*Truy cập giao diện chat tại:* `http://localhost:8501`

---

## 🧪 8. Bộ Benchmark & Đánh giá Khoa học

Dự án cung cấp bộ Benchmark độc lập **150 câu hỏi ground-truth** (`tests/benchmarks/benchmark_150_questions.json`) được phân bổ đồng đều theo ma trận thực nghiệm:

```text
Tổng số câu hỏi: 150
├── 👔 Lĩnh vực Lao động (50 câu)
│   ├── 20 câu Tra cứu Trực tiếp (Direct Retrieval)
│   ├── 20 câu Tình huống Thực tế (Multi-hop Scenario)
│   └── 10 câu Bẫy / Ngoài phạm vi (Negative / Out-of-scope)
├── 🎓 Lĩnh vực Giáo dục & Đại học (50 câu)
│   ├── 20 câu Tra cứu Trực tiếp
│   ├── 20 câu Tình huống Thực tế
│   └── 10 câu Bẫy / Ngoài phạm vi
└── 🏠 Lĩnh vực Thuê trọ & Điện nước (50 câu)
    ├── 20 câu Tra cứu Trực tiếp
    ├── 20 câu Tình huống Thực tế
    └── 10 câu Bẫy / Ngoài phạm vi
```

### Chạy Kiểm toán Tính Đúng đắn Pháp lý của Benchmark
```bash
python -m tests.benchmarks.audit_benchmark_150
```
Báo cáo kiểm toán chi tiết sẽ được tự động cập nhật tại: [`docs/benchmark_150_legal_audit_report.md`](docs/benchmark_150_legal_audit_report.md).

---

## ⚖️ 9. Tuyên bố Miễn trừ Trách nhiệm & Bản quyền

### ⚠️ Tuyên bố Miễn trừ Trách nhiệm (Legal Disclaimer)
- Hệ thống **Vietnamese Legal Chat (LegalChat-NCKH)** là một **công trình nghiên cứu khoa học học thuật** nhằm mục đích thử nghiệm và ứng dụng các phương pháp Xử lý Ngôn ngữ Tự nhiên (NLP) tiên tiến vào ngôn ngữ pháp luật tiếng Việt.
- Nội dung câu trả lời do mô hình sinh ra chỉ mang tính chất **hỗ trợ tham khảo thông tin** cho học sinh, sinh viên và người lao động; **tuyệt đối không thay thế cho văn bản chính thức của cơ quan nhà nước có thẩm quyền hoặc ý kiến tư vấn pháp lý chuyên nghiệp từ luật sư được cấp phép**.
- Nhóm tác giả không chịu bất kỳ trách nhiệm pháp lý nào đối với các quyết định dân sự, kinh tế hoặc tố tụng dựa trên phản hồi của hệ thống.

### 📄 Bản quyền & Trích dẫn (License & Citation)
Mã nguồn dự án được phát hành theo giấy phép **[MIT License](LICENSE)**.

Nếu bạn sử dụng mã nguồn, dữ liệu hoặc phát triển tiếp nối từ đề tài này cho các công bố khoa học, vui lòng trích dẫn theo định dạng:

```bibtex
@misc{vietnamese_legal_chat_2026,
  author = {Nguyen Minh Khanh and Collaborators},
  title = {Vietnamese Legal Chat: Structure-Aware Hybrid RAG with Fine-tuned SLM 3B for Scoped Domains},
  year = {2026},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/gioanbosco1205/Vietnamese_legal_chat}}
}
```

---

<p align="center">
  <b>⭐ Hãy tặng dự án một Star trên GitHub nếu bạn thấy hữu ích cho việc học tập và nghiên cứu! ⭐</b>
</p>
