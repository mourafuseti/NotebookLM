import streamlit as st
import os
import tempfile
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_community.embeddings import HuggingFaceEmbeddings

# NOVA CHAVE CONFIGURADA
os.environ["GOOGLE_API_KEY"] = "AIzaSyDJhGGZBPsiv7pQRXsNc6qJsOj5PqfI9pA"

st.set_page_config(page_title="NotebookLM Kali", page_icon="📚")
st.title("📚 NotebookLM")

@st.cache_resource
def load_models():
    # Mudança para gemini-1.0-pro para evitar erro 404
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.0-pro",
        temperature=0.3,
    )
    # Embeddings locais (Não gasta cota da API)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return llm, embeddings

try:
    llm, embeddings = load_models()
except Exception as e:
    st.error(f"Erro ao carregar modelos: {e}")
    st.stop()

uploaded_file = st.sidebar.file_uploader("Suba seu PDF", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    with st.status("Processando documento localmente..."):
        loader = PyPDFLoader(tmp_path)
        data = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
        chunks = text_splitter.split_documents(data)
        
        vector_db = FAISS.from_documents(chunks, embeddings)
        retriever = vector_db.as_retriever(search_kwargs={"k": 4})

        template = """Responda com base no contexto:
        {context}
        Pergunta: {question}"""
        prompt = ChatPromptTemplate.from_template(template)

        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        rag_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt | llm | StrOutputParser()
        )

    st.success("Documento pronto!")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_input := st.chat_input("Pergunte algo..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"): st.markdown(user_input)
        with st.chat_message("assistant"):
            try:
                full_response = rag_chain.invoke(user_input)
                st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Erro na resposta: {e}")