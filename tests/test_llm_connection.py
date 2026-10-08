#!/usr/bin/env python3
"""
Test script to verify Groq API connection and environment configuration.
Runs with Python standard libraries (no external pip packages required).
"""

import os
import sys
import json
import time
import urllib.request
import urllib.error


def load_env_file(filepath=".env"):
    """Load environment variables from .env file manually without dependencies."""
    if not os.path.exists(filepath):
        # Fallback to parent directory if in tests/
        filepath = os.path.join(os.path.dirname(__file__), "..", ".env")
    
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    if key not in os.environ:
                        os.environ[key] = val


def test_groq_connection():
    load_env_file()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/")
    model_name = os.getenv("OPENAI_MODEL_NAME", "llama-3.1-8b-instant")

    print("=" * 60)
    print("🔍 KIỂM TRA KẾT NỐI GROQ API / CLOUD LLM")
    print("=" * 60)
    print(f"📍 Endpoint: {base_url}/chat/completions")
    print(f"🤖 Model   : {model_name}")

    if not api_key or api_key == "gsk_your_groq_api_key_here":
        print("\n❌ LỖI: Chưa tìm thấy OPENAI_API_KEY trong file .env!")
        print("👉 Vui lòng mở file .env và điền API key dạng 'gsk_...' vào dòng:")
        print("   OPENAI_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxx")
        print("=" * 60)
        return False

    # Mask key for privacy
    masked_key = api_key[:6] + "..." + api_key[-4:] if len(api_key) > 10 else "***"
    print(f"🔑 API Key : {masked_key}")
    print("\n⏳ Đang gửi câu hỏi test đến Groq...")

    payload = {
        "model": model_name,
        "messages": [
            {
                "role": "system",
                "content": "Bạn là Trợ lý ảo tư vấn Pháp luật Việt Nam (Legal Chatbot NCKH)."
            },
            {
                "role": "user",
                "content": "Chào bạn! Hãy giới thiệu ngắn gọn về bản thân trong đúng 1 câu."
            }
        ],
        "temperature": 0.2,
        "max_tokens": 150
    }

    req_data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url=f"{base_url}/chat/completions",
        data=req_data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "LegalChatbot-Test/1.0"
        },
        method="POST"
    )

    start_time = time.time()
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            res_body = response.read().decode("utf-8")
            elapsed = time.time() - start_time
            data = json.loads(res_body)

            reply = data["choices"][0]["message"]["content"].strip()
            tokens_used = data.get("usage", {}).get("total_tokens", "N/A")

            print("\n" + "—" * 60)
            print("✅ KẾT NỐI THÀNH CÔNG RỰC RỠ!")
            print(f"⏱️ Thời gian phản hồi: {elapsed:.2f} giây")
            print(f"📊 Tokens tiêu thụ   : {tokens_used}")
            print("—" * 60)
            print("💬 Câu trả lời từ LLM:")
            print(f"   \"{reply}\"")
            print("=" * 60)
            return True

    except urllib.error.HTTPError as e:
        err_msg = e.read().decode("utf-8")
        print(f"\n❌ LỖI HTTP {e.code}: {e.reason}")
        print(f"Chi tiết lỗi từ Groq: {err_msg}")
        return False
    except Exception as e:
        print(f"\n❌ LỖI KHÔNG XÁC ĐỊNH: {str(e)}")
        return False


if __name__ == "__main__":
    success = test_groq_connection()
    sys.exit(0 if success else 1)
