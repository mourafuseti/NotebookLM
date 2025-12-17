import streamlit as st
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS  # Mudança aqui
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
import tempfile

# Configuração da página Streamlit
st.set_page_config(page_title="Meu NotebookLM", page_icon="📚")
st.title("📚 Meu NotebookLM Particular")

# Sidebar para configuração
with st.sidebar:
    st.header("Configuração")
    api_key = st.text_input("Insira sua Google API Key", type="password")
    uploaded_file = st.file_uploader("Suba um arquivo PDF", type="pdf")
    st.info("O FAISS está sendo usado como motor de busca.")

if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.3)
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    except Exception as e:
        st.error(f"Erro ao configurar IA: {e}")
else:
    st.warning("Por favor, insira sua API Key para começar.")
    st.stop()

# Processamento do arquivo
if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    with st.status("Processando documento..."):
        loader = PyPDFLoader(tmp_path)
        data = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        chunks = text_splitter.split_documents(data)
        
        # Usando FAISS em vez de Chroma
        vector_db = FAISS.from_documents(chunks, embeddings)
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=vector_db.as_retriever()
        )
    st.success("Documento pronto!")

    # Chat interface
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Pergunte algo sobre o documento"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Pensando..."):
                response = qa_chain.invoke(prompt)
                full_response = response["result"]
                st.markdown(full_response)
            
        st.session_state.messages.append({"role": "assistant", "content": full_response})