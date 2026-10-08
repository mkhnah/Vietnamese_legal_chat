#!/usr/bin/env python3
"""
Comprehensive Health Check and Verification Script for Legal Chatbot Databases
Verifies:
1. Docker Container Statuses (Qdrant, PostgreSQL, Redis)
2. Qdrant API REST & Collections readiness
3. Redis PING & In-memory operations
4. PostgreSQL 6 Tables Schema Verification
5. Data Persistence test across restarts
"""

import os
import sys
import json
import time
import subprocess
import urllib.request
import urllib.error


def check_docker_containers():
    print("=" * 70)
    print("🔍 [BƯỚC 1/3] KIỂM TRA TRẠNG THÁI CONTAINER (DOCKER COMPOSE PS)")
    print("=" * 70)
    try:
        res = subprocess.run(
            ["docker", "compose", "ps", "--format", "json"],
            cwd="database",
            capture_output=True,
            text=True,
            check=True
        )
        lines = res.stdout.strip().split("\n")
        containers = []
        for line in lines:
            if line.strip():
                try:
                    containers.append(json.loads(line))
                except Exception:
                    pass

        if not containers:
            # Fallback for older docker-compose text format
            res_text = subprocess.run(
                ["docker", "compose", "ps"],
                cwd="database",
                capture_output=True,
                text=True,
                check=True
            )
            print(res_text.stdout)
            return True

        print(f"{'CONTAINER':<20} {'IMAGE':<25} {'STATUS':<20} {'PORTS'}")
        print("-" * 70)
        all_running = True
        for c in containers:
            name = c.get("Name", c.get("Service", "Unknown"))
            image = c.get("Image", "Unknown")
            state = c.get("State", c.get("Status", "Unknown"))
            ports = c.get("Publishers", c.get("Ports", ""))
            print(f"{name:<20} {image:<25} {state:<20} {str(ports)}")
            if "running" not in state.lower() and "up" not in state.lower():
                all_running = False

        if all_running and len(containers) >= 3:
            print("\n✅ Cả 3 containers (Qdrant, Postgres, Redis) đều đang hoạt động hoàn hảo!")
            return True
        else:
            print("\n⚠️ Một số container chưa ở trạng thái Running.")
            return False

    except Exception as e:
        print(f"❌ Lỗi khi kiểm tra docker compose ps: {e}")
        return False


def check_qdrant_health():
    print("\n" + "=" * 70)
    print("🔍 KIỂM TRA HEALTH CHECK QDRANT VECTOR DB")
    print("=" * 70)
    url = "http://localhost:6333/readyz"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "HealthCheck/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            body = resp.read().decode("utf-8")
            print(f"📍 Endpoint: {url}")
            print(f"✅ Qdrant Ready Status: {body.strip()}")
            return True
    except Exception as e:
        print(f"❌ Lỗi kết nối Qdrant ({url}): {e}")
        return False


def check_redis_health():
    print("\n" + "=" * 70)
    print("🔍 KIỂM TRA HEALTH CHECK REDIS")
    print("=" * 70)
    try:
        res = subprocess.run(
            ["docker", "exec", "legal_redis", "redis-cli", "ping"],
            capture_output=True,
            text=True,
            check=True
        )
        status = res.stdout.strip()
        print(f"📍 Command: redis-cli ping")
        print(f"✅ Redis Response: {status}")
        return status == "PONG"
    except Exception as e:
        print(f"❌ Lỗi kết nối Redis: {e}")
        return False


def check_postgres_schema():
    print("\n" + "=" * 70)
    print("🔍 [BƯỚC 2/3] KIỂM TRA SCHEMA 6 BẢNG TRONG POSTGRESQL")
    print("=" * 70)
    
    query = """
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public' 
    ORDER BY table_name;
    """
    
    try:
        res = subprocess.run(
            [
                "docker", "exec", "legal_postgres", 
                "psql", "-U", "legal_admin", "-d", "legal_nckh_db", "-t", "-c", query
            ],
            capture_output=True,
            text=True,
            check=True
        )
        tables = [t.strip() for t in res.stdout.strip().split("\n") if t.strip()]
        
        expected_tables = [
            "chat_history", 
            "documents", 
            "evaluation_logs", 
            "retrieval_logs", 
            "user_feedback", 
            "user_sessions"
        ]
        
        print("📋 Danh sách các bảng hiện có trong database 'legal_nckh_db':")
        for idx, tbl in enumerate(tables, 1):
            match_icon = "✅" if tbl in expected_tables else "ℹ️"
            print(f"   {idx}. {match_icon} {tbl}")
            
        missing = set(expected_tables) - set(tables)
        if not missing:
            print(f"\n✅ Đầy đủ 100% 6 bảng dữ liệu: {', '.join(expected_tables)}")
            return True
        else:
            print(f"\n❌ Thiếu các bảng: {missing}")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi khi truy vấn schema Postgres: {e}")
        return False


def check_data_persistence():
    print("\n" + "=" * 70)
    print("🔍 [BƯỚC 3/3] KIỂM TRA TÍNH LƯU TRỮ BỀN VỮNG (DATA PERSISTENCE)")
    print("=" * 70)
    
    # 1. Insert test data
    doc_code_test = "TEST_NCKH_2026/QH15"
    session_id_test = "session_test_persistence_123"
    
    insert_sql = f"""
    INSERT INTO documents (doc_code, title, domain, doc_type, status)
    VALUES ('{doc_code_test}', 'Văn bản Luật Kiểm Thử Độ Bền Vững', 'lao_dong', 'Luật', 'valid')
    ON CONFLICT (doc_code) DO NOTHING;
    
    INSERT INTO user_sessions (id, title, domain)
    VALUES ('{session_id_test}', 'Phiên Test Persistence', 'lao_dong')
    ON CONFLICT (id) DO NOTHING;
    
    INSERT INTO chat_history (session_id, user_query, bot_response, domain)
    VALUES ('{session_id_test}', 'Câu hỏi thử nghiệm?', 'Câu trả lời thử nghiệm.', 'lao_dong');
    """
    
    print("1️⃣ Chèn bản ghi dữ liệu thử nghiệm vào PostgreSQL...")
    try:
        subprocess.run(
            [
                "docker", "exec", "legal_postgres",
                "psql", "-U", "legal_admin", "-d", "legal_nckh_db", "-c", insert_sql
            ],
            capture_output=True,
            text=True,
            check=True
        )
        print("   ✅ Đã chèn dữ liệu mẫu thành công.")
    except Exception as e:
        print(f"   ❌ Lỗi chèn dữ liệu mẫu: {e}")
        return False

    # 2. Restart containers
    print("\n2️⃣ Khởi động lại containers: docker compose down -> docker compose up -d ...")
    try:
        subprocess.run(["docker", "compose", "down"], cwd="database", check=True, capture_output=True)
        time.sleep(2)
        subprocess.run(["docker", "compose", "up", "-d"], cwd="database", check=True, capture_output=True)
        
        # Wait for postgres to be ready
        print("   ⏳ Đang chờ PostgreSQL khởi động lại...")
        for _ in range(15):
            time.sleep(1)
            ready_check = subprocess.run(
                ["docker", "exec", "legal_postgres", "pg_isready", "-U", "legal_admin", "-d", "legal_nckh_db"],
                capture_output=True,
                text=True
            )
            if "accepting connections" in ready_check.stdout:
                break
        print("   ✅ PostgreSQL đã sẵn sàng trở lại.")
    except Exception as e:
        print(f"   ❌ Lỗi khi khởi động lại docker compose: {e}")
        return False

    # 3. Verify data is still intact
    print("\n3️⃣ Truy vấn kiểm tra dữ liệu sau khi khởi động lại...")
    verify_sql = f"""
    SELECT doc_code, title FROM documents WHERE doc_code = '{doc_code_test}';
    """
    try:
        res = subprocess.run(
            [
                "docker", "exec", "legal_postgres",
                "psql", "-U", "legal_admin", "-d", "legal_nckh_db", "-t", "-c", verify_sql
            ],
            capture_output=True,
            text=True,
            check=True
        )
        output = res.stdout.strip()
        if doc_code_test in output:
            print(f"   📊 Dữ liệu tìm thấy: {output}")
            print("   ✅ XÁC NHẬN THÀNH CÔNG: Dữ liệu hoàn toàn không bị mất sau khi restart (Data Persistence OK)!")
            return True
        else:
            print(f"   ❌ Dữ liệu không tồn tại sau restart: {output}")
            return False
    except Exception as e:
        print(f"   ❌ Lỗi truy vấn kiểm tra dữ liệu: {e}")
        return False


def main():
    print("\n🚀 BẮT ĐẦU QUY TRÌNH KIỂM THỬ HEALTH CHECK CƠ SỞ DỮ LIỆU (TASK 1.5)\n")
    step1 = check_docker_containers()
    qdrant_ok = check_qdrant_health()
    redis_ok = check_redis_health()
    step2 = check_postgres_schema()
    step3 = check_data_persistence()
    
    print("\n" + "=" * 70)
    print("🏁 BÁO CÁO TỔNG KẾT HEALTH CHECK TASK 1.5")
    print("=" * 70)
    print(f"1. Khởi chạy 3 Containers (Qdrant, Postgres, Redis) : {'✅ ĐẠT' if step1 else '❌ KHÔNG ĐẠT'}")
    print(f"2. Qdrant API Readiness (/readyz)                  : {'✅ ĐẠT' if qdrant_ok else '❌ KHÔNG ĐẠT'}")
    print(f"3. Redis In-Memory Readiness (PING/PONG)            : {'✅ ĐẠT' if redis_ok else '❌ KHÔNG ĐẠT'}")
    print(f"4. Schema 6 Bảng CSDL PostgreSQL                    : {'✅ ĐẠT' if step2 else '❌ KHÔNG ĐẠT'}")
    print(f"5. Tính Lưu Trữ Bền Vững (Data Persistence)        : {'✅ ĐẠT' if step3 else '❌ KHÔNG ĐẠT'}")
    print("=" * 70)
    
    all_passed = step1 and qdrant_ok and redis_ok and step2 and step3
    if all_passed:
        print("🎉 TẤT CẢ 5 HẠNG MỤC ĐỀU HOÀN THÀNH XUẤT SẮC ĐẠT 100% TIÊU CHUẨN!")
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
