# 📚 Meu NotebookLM Particular

Este é um projeto de **RAG (Retrieval-Augmented Generation)** que permite fazer upload de arquivos PDF e conversar com o conteúdo deles usando a inteligência artificial do **Google Gemini**.

## 🚀 Funcionalidades

* **Upload de PDF:** Analise seus próprios documentos locais.
* **Busca Semântica:** Utiliza **FAISS** para encontrar as partes mais relevantes do texto.
* **Chat Inteligente:** Respostas precisas baseadas apenas no conteúdo do documento.
* **Interface Web:** Criada com **Streamlit** para facilidade de uso.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.12 (Recomendado)
* **LLM:** Google Gemini (via LangChain)
* **Embeddings:** Google Generative AI Embeddings
* **Banco de Dados Vetorial:** FAISS
* **Interface:** Streamlit

## 📋 Pré-requisitos

1. **Python 3.12:** Certifique-se de não usar a versão 3.14 (experimental).
2. **Google API Key:** Obtenha sua chave gratuita no [Google AI Studio](https://aistudio.google.com/app/apikey).

## 🔧 Instalação e Configuração

Siga os passos abaixo no seu terminal (Windows PowerShell):

1. **Clone ou baixe este repositório** para uma pasta (ex: `C:\Users\Desktop\e`).
2. **Crie um ambiente virtual:**
```powershell
py -3.12 -m venv venv

```


3. **Habilite a execução de scripts (se necessário):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

```


4. **Ative o ambiente:**
```powershell
.\venv\Scripts\activate

```


5. **Instale as dependências:**
```powershell
python -m pip install streamlit langchain-google-genai langchain-community faiss-cpu pypdf

```



## 🏃 Como Rodar

Com o ambiente virtual ativado, execute:

```powershell
python -m streamlit run app.py

```

---

## 📖 Como usar

1. Ao abrir a página no navegador, insira sua **API Key** na barra lateral.
2. Faça o upload do seu arquivo **PDF**.
3. Aguarde a mensagem "Documento pronto!".
4. Use o campo de chat para fazer perguntas sobre o conteúdo do arquivo.

---

