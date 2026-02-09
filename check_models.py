import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ Lỗi: Chưa tìm thấy API Key trong file .env")
else:
    print(f"🔑 Đang kiểm tra Key: {api_key[:10]}...")
    genai.configure(api_key=api_key)

    print("\n--- DANH SÁCH MODEL EMBEDDING CÓ SẴN ---")
    try:
        found = False
        for m in genai.list_models():
            if 'embed' in m.name:
                print(f"✅ {m.name}")
                found = True
        
        if not found:
            print("❌ Không tìm thấy model Embedding nào. Kiểm tra lại quyền của Key.")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {e}")