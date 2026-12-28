# 🤖 Chatbot Inteligente Baseado em PDFs (RAG)

Um assistente virtual inteligente capaz de ler, interpretar e responder perguntas com base no conteúdo de documentos PDF fornecidos pelo usuário, utilizando arquitetura RAG (Retrieval-Augmented Generation) e modelos de Inteligência Artificial da OpenAI.

O objetivo é transformar documentos extensos em fontes de conhecimento consultáveis por meio de uma conversa natural.

---

# 🚀 Funcionalidades

- Upload de Documentos: Envio de arquivos PDF diretamente pela interface.
- Extração de Texto: Leitura e processamento do conteúdo dos documentos.
- Busca Semântica: Recuperação dos trechos mais relevantes utilizando embeddings e similaridade por cosseno.
- Respostas Contextualizadas: Geração de respostas com base no conteúdo recuperado do documento.
- Redução de Alucinações: Orientação do modelo para não inventar informações que não estejam presentes no contexto fornecido.
- Histórico de Conversa: Mantém as perguntas e respostas durante a sessão.

---

# 🛠️ Tecnologias Utilizadas

Tecnologia| Aplicação
Python 3.10+| Linguagem principal
Streamlit| Interface web interativa
OpenAI API| Inteligência Artificial
GPT-4o-mini| Geração de respostas
text-embedding-3-small| Geração de embeddings
PyPDF| Extração de texto dos PDFs
NumPy| Cálculos de similaridade vetorial
python-dotenv| Gerenciamento de variáveis de ambiente

---

# ⚙️ Como Funciona (Arquitetura RAG)

O projeto utiliza o conceito de Retrieval-Augmented Generation (RAG), dividido em quatro etapas:

## 1. Ingestão de Dados

O usuário envia um documento PDF. O sistema realiza a extração do texto utilizando a biblioteca PyPDF.

## 2. Processamento e Embeddings

O conteúdo extraído é dividido em pequenos blocos (chunks). Cada bloco é convertido em uma representação vetorial utilizando o modelo de embeddings da OpenAI.

## 3. Recuperação de Informações (Retrieval)

Quando o usuário realiza uma pergunta, o sistema transforma a pergunta em um vetor e calcula a similaridade com os blocos do documento, selecionando os trechos mais relevantes.

## 4. Geração da Resposta (Generation)

Os trechos recuperados são enviados junto com a pergunta para o modelo GPT-4o-mini, que produz uma resposta contextualizada em linguagem natural.

---

# 📦 Instalação e Uso

## 1. Clone o repositório

git clone https://github.com/SEU-USUARIO/meu-chatbot-pdf.git

cd meu-chatbot-pdf

## 2. Crie um ambiente virtual

python -m venv venv

Ative o ambiente virtual:

Windows

venv\Scripts\activate

Linux / macOS

source venv/bin/activate

## 3. Instale as dependências

pip install -r requirements.txt

## 4. Configure a chave da API

Crie um arquivo ".env" na raiz do projeto:

OPENAI_API_KEY=sua-chave-api

Importante: Nunca compartilhe sua chave de API ou envie o arquivo ".env" para o GitHub.

## 5. Execute a aplicação

streamlit run app.py

A aplicação será aberta no navegador, permitindo enviar documentos PDF e conversar com o conteúdo.

---

📁 Estrutura do Projeto

meu-chatbot-pdf/

│

├── app.py

│   └── Interface e lógica principal do chatbot

│

├── requirements.txt

│   └── Dependências do projeto

│

├── .gitignore

│   └── Proteção de arquivos sensíveis e temporários

│

└── README.md
    └── Documentação do projeto

---

# 🔒 Segurança e Limitações

- A chave da API é armazenada em variável de ambiente.
- Os documentos são processados durante a sessão, sem armazenamento persistente.
- PDFs digitalizados como imagem necessitam de OCR para extração de texto.
- As chamadas à API da OpenAI podem gerar custos.
- Recomenda-se não enviar documentos confidenciais ou dados pessoais sensíveis.

---

# 🔮 Melhorias Futuras

- Suporte para múltiplos arquivos PDF.
- Implementação de banco de dados vetorial FAISS ou ChromaDB.
- Integração com Google Gemini e modelos locais.
- Implementação de OCR para documentos digitalizados.
- Identificação das páginas de origem das respostas.
- Histórico persistente de conversas.
- Interface personalizada e responsiva.
- Publicação da aplicação na nuvem.

---

🎯 Objetivo do Projeto

Desenvolver uma aplicação prática de Inteligência Artificial Generativa, explorando técnicas de processamento de documentos, embeddings, recuperação semântica e arquitetura RAG.

Este projeto faz parte da minha jornada de aprendizado em Python, Inteligência Artificial, Machine Learning e desenvolvimento de aplicações inteligentes.

---

Desenvolvido por Sandra Souza 💻

Transformando conhecimento em soluções com tecnologia e Inteligência Artificial.
