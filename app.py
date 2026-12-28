import os
from typing import List

import numpy as np
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv()

st.set_page_config(page_title="Meu Chatbot PDF", page_icon="📄", layout="wide")
st.title("📄 Meu Chatbot PDF")
st.write("Envie um arquivo PDF e faça perguntas sobre o conteúdo dele.")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("A chave OPENAI_API_KEY não foi configurada. Crie um arquivo .env com sua chave.")
    st.code("OPENAI_API_KEY=sua-chave-aqui")
    st.stop()

client = OpenAI(api_key=api_key)


def extract_text(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()


def split_text(text: str, chunk_size: int = 1200, overlap: int = 200) -> List[str]:
    text = " ".join(text.split())
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks


def create_embeddings(texts: List[str]) -> np.ndarray:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    return np.array([item.embedding for item in response.data], dtype=np.float32)


def retrieve_relevant_chunks(question: str, chunks: List[str], embeddings: np.ndarray, top_k: int = 4):
    question_embedding = create_embeddings([question])[0]
    chunk_norms = np.linalg.norm(embeddings, axis=1)
    question_norm = np.linalg.norm(question_embedding)
    similarities = (embeddings @ question_embedding) / (chunk_norms * question_norm + 1e-10)
    best_indices = np.argsort(similarities)[::-1][:top_k]
    return [chunks[i] for i in best_indices]


with st.sidebar:
    st.header("Documento")
    uploaded_pdf = st.file_uploader("Selecione um arquivo PDF", type=["pdf"])
    st.caption("O PDF é processado durante esta sessão. Não compartilhe documentos confidenciais.")

if uploaded_pdf:
    if st.session_state.get("file_name") != uploaded_pdf.name:
        with st.spinner("Lendo e preparando o PDF..."):
            try:
                document_text = extract_text(uploaded_pdf)
                if not document_text:
                    st.error("Não foi possível extrair texto. O PDF pode ser digitalizado como imagem ou estar vazio.")
                    st.stop()

                chunks = split_text(document_text)
                embeddings = create_embeddings(chunks)

                st.session_state["file_name"] = uploaded_pdf.name
                st.session_state["chunks"] = chunks
                st.session_state["embeddings"] = embeddings
                st.session_state["messages"] = []
            except Exception as exc:
                st.error(f"Erro ao processar o PDF: {exc}")
                st.stop()

    st.success(f"Documento carregado: {uploaded_pdf.name}")
    st.caption(f"{len(st.session_state['chunks'])} trechos preparados para consulta.")

    for message in st.session_state.get("messages", []):
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Digite sua pergunta sobre o PDF...")
    if question:
        st.session_state["messages"].append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Analisando o documento..."):
                try:
                    context_chunks = retrieve_relevant_chunks(
                        question,
                        st.session_state["chunks"],
                        st.session_state["embeddings"]
                    )
                    context = "\n\n---\n\n".join(context_chunks)

                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "Você é um assistente que responde perguntas com base no PDF fornecido. "
                                    "Use o contexto como fonte principal. Se a informação não estiver no contexto, "
                                    "diga claramente que não encontrou essa informação no documento. "
                                    "Responda em português, com clareza."
                                )
                            },
                            {
                                "role": "user",
                                "content": f"Contexto extraído do PDF:\n{context}\n\nPergunta: {question}"
                            }
                        ],
                        temperature=0.2
                    )
                    answer = response.choices[0].message.content or "Não foi possível gerar uma resposta."
                    st.markdown(answer)
                    st.session_state["messages"].append({"role": "assistant", "content": answer})
                except Exception as exc:
                    error_message = f"Não foi possível responder: {exc}"
                    st.error(error_message)
                    st.session_state["messages"].append({"role": "assistant", "content": error_message})
else:
    st.info("Para começar, envie um PDF pelo painel à esquerda.")
