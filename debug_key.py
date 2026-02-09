import os
from dotenv import load_dotenv
import google.generativeai as genai

print("--- BẮT ĐẦU KIỂM TRA ---")

# 1. Kiểm tra file .env có tồn tại không
if os.path.exists(".env"):
    print("✅ Đã tìm thấy file .env")
else:
    print("❌ LỖI: Không tìm thấy file .env ở thư mục này!")
    print(f"Thư mục hiện tại: {os.getcwd()}")
    exit()

# 2. Load biến môi trường
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ LỖI: Đọc được file .env nhưng KHÔNG thấy dòng GOOGLE_API_KEY!")
    print("👉 Hãy mở file .env và kiểm tra xem đã lưu đúng chưa.")
    exit()
else:
    print(f"✅ Đã đọc được API Key: {api_key[:5]}...{api_key[-5:]}")

# 3. Test kết nối Google
print("⏳ Đang kết nối tới Google AI...")
try:
    genai.configure(api_key=api_key)
    
    # Lấy danh sách model
    models = list(genai.list_models())
    
    print(f"✅ Kết nối thành công! Tìm thấy {len(models)} model.")
    
    # Tìm model embedding
    found_embed = False
    for m in models:
        if "embed" in m.name:
            print(f"   -> Có sẵn model: {m.name}")
            found_embed = True
            
    if found_embed:
        print("\n🎉 CHÚC MỪNG! Mọi thứ đã sẵn sàng. Bạn có thể chạy app.py ngay.")
    else:
        print("\n⚠️ Cảnh báo: Key hoạt động nhưng không thấy model Embedding nào.")

except Exception as e:
    print(f"\n❌ LỖI KẾT NỐI NGHIÊM TRỌNG:\n{e}")

print("--- KẾT THÚC ---")