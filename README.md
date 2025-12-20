# 👋🏻 Leonardo de Moura Fuseti

Estudante de Defesa Cibernetica no Polo Estacio Piumhi MG . Formação tecnica em Tecnico em Redes de Computadores no IFMG Bambui MG 2018 , intusiasta na programação gostando muito de Python e evoluindo dia a dia .

### Conecte-se comigo

[![Perfil DIO](https://img.shields.io/badge/-Meu%20Perfil%20na%20DIO-30A3DC?style=for-the-badge)](https://www.dio.me/users/mourafuseti)
[![E-mail](https://img.shields.io/badge/-Email-000?style=for-the-badge&logo=microsoft-outlook&logoColor=E94D5F)](mailto:mourafuseti@gmail.com)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-000?style=for-the-badge&logo=linkedin&logoColor=30A3DC)](https://www.linkedin.com/in/leonardo-moura-fuseti-4052b0359/)

### Habilidades

![HTML](https://img.shields.io/badge/HTML-000?style=for-the-badge&logo=html5&logoColor=30A3DC)
![CSS3](https://img.shields.io/badge/CSS3-000?style=for-the-badge&logo=css3&logoColor=E94D5F)
![JavaScript](https://img.shields.io/badge/JavaScript-000?style=for-the-badge&logo=javascript&logoColor=F0DB4F)
![Sass](https://img.shields.io/badge/SASS-000?style=for-the-badge&logo=sass&logoColor=CD6799)
![Bootstrap](https://img.shields.io/badge/bootstrap-000?style=for-the-badge&logo=bootstrap&logoColor=553C7B)
[![Git](https://img.shields.io/badge/Git-000?style=for-the-badge&logo=git&logoColor=E94D5F)](https://git-scm.com/doc)
[![GitHub](https://img.shields.io/badge/GitHub-000?style=for-the-badge&logo=github&logoColor=30A3DC)](https://docs.github.com/)

### GitHub Stats

![GitHub Stats](https://github-readme-stats.vercel.app/api?username=mourafuseti&theme=transparent&bg_color=000&border_color=30A3DC&show_icons=true&icon_color=30A3DC&title_color=E94D5F&text_color=FFF)

Aqui está um **README.md** profissional, completo e bem formatado para o seu projeto **SCANFULL v7.1**, com base no código fornecido:

---
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Tkinter](https://img.shields.io/badge/GUI-IA-green)
![License](https://img.shields.io/badge/License-Gratuita-red)
![Version](https://img.shields.io/badge/Version-1.0-orange)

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

