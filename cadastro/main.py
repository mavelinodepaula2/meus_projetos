from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import  BaseModel
from BD import usuario

main = FastAPI()

class dados_usario(BaseModel):
    nome: str
    email: str
    senha: str

@main.get("/")
def index():
    return FileResponse("templates/index.html")

@main.post("/cadastro")
def cadastro (dados: dados_usario):
    if len(dados.senha) < 6:
        return {"error": "A senha muito curta"}
    elif len(dados.senha) > 6:
        return {"error": "A senha muito longa"}
    else:
        novo_usuario = usuario.create(nome=dados.nome, email=dados.email, senha=dados.senha)
        return {"message": "Usuário cadastrado com sucesso"}

@main.delete("/deletar/{email}")
def deletar_usuario(email: str):
    query = usuario.delete().where(usuario.email == email).execute()
    if query == 0:
     return {"message": "Usuário deletado com sucesso"}