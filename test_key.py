import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Load API Key
load_dotenv()

print(f"Đang kiểm tra Key: {os.getenv('GOOGLE_API_KEY')[:10]}...")

try:
    # Thử model mới nhất
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
    vector = embeddings.embed_query("Xin chào Việt Nam")
    print("✅ THÀNH CÔNG! Model text-embedding-004 hoạt động tốt.")
    print(f"Độ dài vector: {len(vector)}")
except Exception as e:
    print(f"❌ LỖI text-embedding-004: {e}")
    
    # Nếu lỗi, thử fallback về model cũ
    try:
        print("\nĐang thử model cũ embedding-001...")
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        vector = embeddings.embed_query("Xin chào")
        print("✅ THÀNH CÔNG! Hãy dùng model 'models/embedding-001' trong code của bạn.")
    except Exception as e2:
        print(f"❌ Cả 2 model đều chết. Kiểm tra lại API Key hoặc Tài khoản Google của bạn.")