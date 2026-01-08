
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma.vectorstores import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings
from dotenv import load_dotenv

load_dotenv()
import os

BASE ='base'
def criar_bd(embedding_model=None):
    documentos = carregar_documents()
    chunks = dividir_em_chunks(documentos)
    if embedding_model is None:
        embedding = FastEmbedEmbeddings()
    else:
        embedding = embedding_model
    criar_vetor_db(chunks, embedding)


def carregar_documents():
    loader = PyPDFDirectoryLoader(BASE, glob="*.pdf")
    documentos = loader.load()
    return documentos


def dividir_em_chunks(documentos):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200, 
        length_function=len,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(documentos)
    return chunks

def criar_vetor_db(chunks, embedding):
    vetor_db = Chroma(embedding_function=embedding, persist_directory="db")
    vetor_db.add_documents(chunks)
    print("Vetor DB criado com sucesso.")



if __name__ == "__main__":
    criar_bd()