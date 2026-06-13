import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

# --------------------------------
# Environment
# --------------------------------
load_dotenv()


# --------------------------------
# Page Config
# --------------------------------
st.set_page_config(
    page_title="Multi PDF Question Answering System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Chat With Your PDFs")

# --------------------------------
# Session State
# --------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None



# --------------------------------
# Extract Documents with Metadata
# --------------------------------
def extract_documents(pdf):

    documents = []

    reader = PdfReader(pdf)

    for page_num, page in enumerate(reader.pages):

        page_text = page.extract_text()

        if page_text:

            documents.append(
                Document(
                    page_content=page_text,
                    metadata={
                        "source": pdf.name,
                        "page": page_num + 1
                    }
                )
            )

    return documents


# --------------------------------
# Chunk Documents
# --------------------------------
def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunked_docs = splitter.split_documents(
        documents
    )

    return chunked_docs


# --------------------------------
# Embeddings
# --------------------------------
@st.cache_resource
def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# --------------------------------
# Vector Store
# --------------------------------
def create_vector_store(documents):

    embeddings = get_embeddings()

    return FAISS.from_documents(
        documents,
        embeddings
    )


# --------------------------------
# Gemini Model
# --------------------------------
@st.cache_resource
def get_llm():

    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.3
    )


# --------------------------------
# Answer Question
# --------------------------------
def answer_question(question, vector_store):

    docs = vector_store.similarity_search(
        question,
        k=5
    )

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a helpful PDF assistant.

Answer ONLY from the context.

If the answer is not available,
reply:

Answer not found in uploaded documents.

Context:
{context}

Question:
{question}

Answer:
"""

    try:

        llm = get_llm()

        response = llm.invoke(prompt)

        return response.content, docs

    except Exception as e:

        error_message = str(e)

        if "RESOURCE_EXHAUSTED" in error_message:

            return (
                "⚠️ Gemini quota exceeded. Please wait a few minutes and try again, or use another Gemini API key/project.",
                docs
            )

        elif "API key expired" in error_message:

            return (
                "⚠️ Gemini API key is invalid or expired. Please update your GOOGLE_API_KEY in the .env file.",
                docs
            )

        else:

            return (
                f"⚠️ Error: {error_message}",
                docs
            )

# --------------------------------
# Sidebar
# --------------------------------
with st.sidebar:

    st.header("📂 Upload PDFs")

    pdfs = st.file_uploader(
        "Choose PDFs",
        type="pdf",
        accept_multiple_files=True
    )

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    if pdfs:

        with st.spinner(
            "🔄 Processing PDFs..."
        ):

            # Always rebuild vector store
            st.session_state.vector_store = None

            all_documents = []

            for pdf in pdfs:

                docs = extract_documents(pdf)

                all_documents.extend(
                    docs
                )

            chunked_docs = chunk_documents(
                all_documents
            )

            vector_store = create_vector_store(
                chunked_docs
            )

            st.session_state.vector_store = (
                vector_store
            )

            st.session_state.total_pages = (
                len(all_documents)
            )

            st.session_state.total_chunks = (
                len(chunked_docs)
            )

        st.success(
            "✅ PDFs Processed Successfully"
        )

        st.write(
            f"📚 Files: {len(pdfs)}"
        )

        st.write(
            f"📄 Pages: {st.session_state.total_pages}"
        )

        st.write(
            f"🧩 Chunks: {st.session_state.total_chunks}"
        )

        with st.expander(
            "Uploaded Files"
        ):

            for pdf in pdfs:

                st.write(
                    f"• {pdf.name}"
                )

# --------------------------------
# Display Chat
# --------------------------------
for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

# --------------------------------
# Chat Input
# --------------------------------
if st.session_state.vector_store:

    question = st.chat_input(
        "Ask a question about your PDFs..."
    )

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("🤖 Thinking..."):

                answer, docs = answer_question(
                    question,
                    st.session_state.vector_store
                )

                st.markdown(answer)

                with st.expander("📚 Sources Used"):

                    for doc in docs[:3]:

                        file_name = doc.metadata.get(
                            "source",
                            "Unknown File"
                        )

                        page_num = doc.metadata.get(
                            "page",
                            "Unknown"
                        )

                        st.markdown(
                            f"### 📄 {file_name}"
                        )

                        st.markdown(
                            f"**Page:** {page_num}"
                        )

                        st.info(
                            doc.page_content[:500] + "..."
                            if len(doc.page_content) > 500
                            else doc.page_content
                        )

                        st.divider()

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

else:

    st.info(
        "👈 Upload one or more PDFs to start chatting."
    )