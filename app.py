import streamlit as st
import tempfile
import os
from rag_engine import process_pdf, get_answer

st.set_page_config(page_title="Chat PDF", page_icon="📄")
st.title("📄 Chat với tài liệu PDF (RAG Demo)")


# ======================
# Upload Sidebar
# ======================
with st.sidebar:

    st.header("Upload tài liệu")
    uploaded_file = st.file_uploader("Chọn file PDF", type="pdf")

    if uploaded_file is not None:

        current_file_name = uploaded_file.name

        if (
            "last_uploaded_file" not in st.session_state
            or st.session_state.last_uploaded_file != current_file_name
        ):

            st.info("Đang xử lý file mới...")

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as tmp_file:

                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            try:
                with st.spinner("AI đang đọc tài liệu..."):

                    retriever = process_pdf(tmp_path)

                    if retriever is None:
                        st.error("❌ Xử lý PDF thất bại.")
                    else:
                        st.session_state.retriever = retriever
                        st.session_state.last_uploaded_file = current_file_name
                        st.session_state.messages = []
                        st.success("✅ Đã học xong tài liệu!")

            except Exception as e:
                st.error(f"Lỗi: {e}")

            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)

        else:
            st.success(f"Đang chat với: {current_file_name}")


# ======================
# Chat UI
# ======================
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Hỏi gì đó về tài liệu này..."):

    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    if "retriever" in st.session_state:

        with st.chat_message("assistant"):
            with st.spinner("AI đang suy nghĩ..."):
                try:
                    answer = get_answer(
                        st.session_state.retriever,
                        prompt
                    )

                    st.markdown(answer)

                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )

                except Exception as e:
                    st.error(f"Có lỗi xảy ra: {e}")
    else:
        st.warning("⚠️ Vui lòng upload file PDF trước.")