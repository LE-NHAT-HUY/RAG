import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)
from langchain_chroma import Chroma

from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate


# ======================
# Load API KEY
# ======================
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("❌ Không tìm thấy GOOGLE_API_KEY trong file .env")


# ======================
# Xử lý PDF -> Retriever
# ======================
def process_pdf(pdf_path):

    try:
        print("📄 --- Đang xử lý PDF ---")

        loader = PyPDFLoader(pdf_path)
        docs = loader.load()

        if not docs:
            raise ValueError("PDF rỗng hoặc không đọc được")

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        splits = text_splitter.split_documents(docs)

        # Embedding chuẩn Gemini hiện tại
        embeddings = GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-001",
            google_api_key=GOOGLE_API_KEY
        )

        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=embeddings
        )

        return vectorstore.as_retriever()

    except Exception as e:
        print("❌ Lỗi xử lý PDF:", e)
        return None


# ======================
# Hỏi đáp RAG
# ======================
def get_answer(retriever, question):

    if retriever is None:
        return "❌ Chưa xử lý PDF thành công."

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        google_api_key=GOOGLE_API_KEY
    )

    system_prompt = (
        "Bạn là một trợ lý ảo hữu ích. "
        "Sử dụng thông tin ngữ cảnh dưới đây để trả lời câu hỏi. "
        "Nếu không biết thì nói là không biết.\n\n"
        "{context}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}")
        ]
    )

    question_answer_chain = create_stuff_documents_chain(
        llm,
        prompt
    )

    rag_chain = create_retrieval_chain(
        retriever,
        question_answer_chain
    )

    response = rag_chain.invoke({"input": question})

    return response.get("answer", "❌ Không tạo được câu trả lời.")