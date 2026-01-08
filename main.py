
print("--- Starting main.py ---")
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_chroma.vectorstores import Chroma
from dotenv import load_dotenv # This needs to stay for load_dotenv() call
import os
import shutil
print("--- Imports completed ---")

load_dotenv()

# Global embedding model loading
print("--- Loading Embedding Model (FastEmbed)... ---")
embedding_model = FastEmbedEmbeddings()
print("--- Embedding Model Loaded ---")

app = FastAPI()
print("--- App instance created ---")

# Mount static files for the frontend
app.mount("/static", StaticFiles(directory="static", html=True), name="static")

caminho_db = "db"
base_dir = "base"
os.makedirs(base_dir, exist_ok=True)

prompt_template = """Você é um assistente IA que ajuda os usuários a encontrar informações em um 
banco de dados de documentos. Use o banco de dados para responder às perguntas {pergunta} dos usuários da 
melhor maneira possível. com base nas informações disponíveis em {base_conhecimento}."""

class Pergunta(BaseModel):
    texto: str

@app.get("/")
def read_root():
    return RedirectResponse(url="/static/index.html")

@app.post("/chat")
def chat_endpoint(pergunta: Pergunta):
    try:
        from langchain_groq import ChatGroq
        from langchain_core.prompts import ChatPromptTemplate
        
        # Use global embedding model
        embedding = embedding_model
        modelo = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

        if not os.path.exists(caminho_db):
             return {"resposta": "Banco de dados não encontrado. Por favor, recrie o banco de dados."}
             
        database = Chroma(persist_directory=caminho_db, embedding_function=embedding)
        
        resultados = database.similarity_search_with_relevance_scores(pergunta.texto, k=10)
        
        if len(resultados) == 0:
            return {"resposta": "Desculpe, não encontrei informações relevantes no banco de dados."}
        
        texto_resultado = []
        for resultado in resultados:
            texto = resultado[0].page_content
            texto_resultado.append(texto)
                
        base_conhecimento = "\n\n----\n\n\n".join(texto_resultado)

        prompt = ChatPromptTemplate.from_template(prompt_template)
        
        chain_input = {
            "pergunta": pergunta.texto,
            "base_conhecimento": base_conhecimento
        }
        
        messages = prompt.invoke(chain_input)
        resposta = modelo.invoke(messages)
        
        return {"resposta": resposta.content}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/files")
def list_files():
    files = []
    if os.path.exists(base_dir):
        files = [f for f in os.listdir(base_dir) if f.endswith('.pdf')]
    return {"files": files}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_location = os.path.join(base_dir, file.filename)
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": file.filename, "message": "Arquivo enviado com sucesso."}

@app.delete("/files/{filename}")
def delete_file(filename: str):
    file_path = os.path.join(base_dir, filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        return {"message": f"Arquivo {filename} deletado com sucesso."}
    else:
        raise HTTPException(status_code=404, detail="Arquivo não encontrado")

@app.post("/rebuild")
def rebuild_db():
    import criar_bd
    try:
        # Check if there are any files to process
        if not os.path.exists(base_dir):
            raise HTTPException(status_code=400, detail="Pasta 'base' não encontrada")
        
        pdf_files = [f for f in os.listdir(base_dir) if f.endswith('.pdf')]
        if len(pdf_files) == 0:
            raise HTTPException(status_code=400, detail="Nenhum arquivo PDF encontrado na pasta 'base'. Por favor, faça upload de pelo menos um arquivo PDF.")
        
        # Clear existing DB to avoid dimension mismatch
        if os.path.exists(caminho_db):
            shutil.rmtree(caminho_db)
            
        # Pass global embedding model to avoid reloading
        criar_bd.criar_bd(embedding_model=embedding_model)
        return {"message": f"Banco de dados recriado com sucesso com {len(pdf_files)} arquivo(s)."}
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Erro ao recriar banco: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)