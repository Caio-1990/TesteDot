# main.py
# API de Biblioteca Virtual - FastAPI
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

# Importações dos módulos locais
from database import engine, get_db, Base
from models import Livro
from schemas import LivroCreate, LivroResponse, LivroSearch

# Criar as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Criar a aplicação FastAPI
app = FastAPI(
    title="API Biblioteca Virtual",
    description="API para gerenciamento de livros em uma biblioteca virtual",
    version="1.0.0"
)

# ============================================
# ENDPOINTS DA API
# ============================================

@app.get("/")
def raiz():
    """
    Endpoint raiz - Retorna mensagem de boas-vindas.
    """
    return {
        "mensagem": "Bem-vindo à API da Biblioteca Virtual",
        "documentação": "/docs",
        "versão": "1.0.0"
    }

@app.post("/livros/", response_model=LivroResponse, status_code=201)
def criar_livro(livro: LivroCreate, db: Session = Depends(get_db)):
    """
    Endpoint para cadastrar um novo livro.
    
    Parâmetros:
    - livro: Dados do livro a ser criado (título, autor, data_publicacao, resumo)
    - db: Sessão do banco de dados (injetada automaticamente)
    
    Retorna:
    - O livro criado com seu ID
    """
    # Criar novo objeto Livro com os dados fornecidos
    db_livro = Livro(
        titulo=livro.titulo,
        autor=livro.autor,
        data_publicacao=livro.data_publicacao,
        resumo=livro.resumo
    )
    
    # Adicionar ao banco de dados
    db.add(db_livro)
    db.commit()
    db.refresh(db_livro)
    
    return db_livro

@app.get("/livros/", response_model=List[LivroResponse])
def listar_livros(
    titulo: Optional[str] = Query(None, description="Filtrar por título"),
    autor: Optional[str] = Query(None, description="Filtrar por autor"),
    db: Session = Depends(get_db)
):
    """
    Endpoint para consultar livros com filtros opcionais.
    
    Parâmetros:
    - titulo: Filtro opcional por título (busca parcial)
    - autor: Filtro opcional por autor (busca parcial)
    - db: Sessão do banco de dados
    
    Retorna:
    - Lista de livros que correspondem aos filtros
    """
    # Iniciar query base
    query = db.query(Livro)
    
    # Aplicar filtros se fornecidos
    if titulo:
        # Busca parcial (case-insensitive)
        query = query.filter(Livro.titulo.ilike(f"%{titulo}%"))
    
    if autor:
        # Busca parcial (case-insensitive)
        query = query.filter(Livro.autor.ilike(f"%{autor}%"))
    
    # Executar query e retornar resultados
    livros = query.all()
    return livros

@app.get("/livros/{livro_id}", response_model=LivroResponse)
def obter_livro(livro_id: int, db: Session = Depends(get_db)):
    """
    Endpoint para obter um livro específico pelo ID.
    
    Parâmetros:
    - livro_id: ID do livro a ser buscado
    - db: Sessão do banco de dados
    
    Retorna:
    - O livro encontrado
    
    Erros:
    - 404: Livro não encontrado
    """
    livro = db.query(Livro).filter(Livro.id == livro_id).first()
    
    if livro is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado")
    
    return livro

@app.put("/livros/{livro_id}", response_model=LivroResponse)
def atualizar_livro(livro_id: int, livro: LivroCreate, db: Session = Depends(get_db)):
    """
    Endpoint para atualizar um livro existente.
    
    Parâmetros:
    - livro_id: ID do livro a ser atualizado
    - livro: Novos dados do livro
    - db: Sessão do banco de dados
    
    Retorna:
    - O livro atualizado
    
    Erros:
    - 404: Livro não encontrado
    """
    db_livro = db.query(Livro).filter(Livro.id == livro_id).first()
    
    if db_livro is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado")
    
    # Atualizar os campos
    db_livro.titulo = livro.titulo
    db_livro.autor = livro.autor
    db_livro.data_publicacao = livro.data_publicacao
    db_livro.resumo = livro.resumo
    
    db.commit()
    db.refresh(db_livro)
    
    return db_livro

@app.delete("/livros/{livro_id}", status_code=204)
def excluir_livro(livro_id: int, db: Session = Depends(get_db)):
    """
    Endpoint para excluir um livro.
    
    Parâmetros:
    - livro_id: ID do livro a ser excluído
    - db: Sessão do banco de dados
    
    Erros:
    - 404: Livro não encontrado
    """
    db_livro = db.query(Livro).filter(Livro.id == livro_id).first()
    
    if db_livro is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado")
    
    db.delete(db_livro)
    db.commit()
    
    return None

@app.post("/livros/buscar/", response_model=List[LivroResponse])
def buscar_livros(filtros: LivroSearch, db: Session = Depends(get_db)):
    """
    Endpoint alternativo para buscar livros usando JSON.
    
    Parâmetros:
    - filtros: Objeto com título e/ou autor para busca
    - db: Sessão do banco de dados
    
    Retorna:
    - Lista de livros que correspondem aos filtros
    """
    query = db.query(Livro)
    
    if filtros.titulo:
        query = query.filter(Livro.titulo.ilike(f"%{filtros.titulo}%"))
    
    if filtros.autor:
        query = query.filter(Livro.autor.ilike(f"%{filtros.autor}%"))
    
    return query.all()

# ============================================
# EXECUTAR O SERVIDOR
# ============================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)