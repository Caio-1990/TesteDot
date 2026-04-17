# schemas.py
# Schemas Pydantic para validação de dados
from pydantic import BaseModel, Field, ConfigDict
from datetime import date
from typing import Optional

class LivroBase(BaseModel):
    """
    Schema base para Livro.
    Usado como base para outros schemas.
    
    Attributes:
        titulo (str): Título do livro (obrigatório, máximo 200 caracteres)
        autor (str): Autor do livro (obrigatório, máximo 200 caracteres)
        data_publicacao (date, optional): Data de publicação
        resumo (str, optional): Resumo do livro (máximo 2000 caracteres)
    """
    titulo: str = Field(
        ..., 
        description="Título do livro", 
        min_length=1,
        max_length=200,
        examples=["Python para Iniciantes"]
    )
    autor: str = Field(
        ..., 
        description="Autor do livro", 
        min_length=1,
        max_length=200,
        examples=["João Silva"]
    )
    data_publicacao: Optional[date] = Field(
        None, 
        description="Data de publicação",
        examples=["2024-01-15"]
    )
    resumo: Optional[str] = Field(
        None, 
        description="Resumo do livro", 
        max_length=2000,
        examples=["Um guia completo para aprender Python do zero"]
    )

class LivroCreate(LivroBase):
    """
    Schema para criação de um novo livro.
    Herda todos os campos de LivroBase.
    Usado no endpoint POST /livros/
    """
    pass

class LivroUpdate(LivroBase):
    """
    Schema para atualização de um livro existente.
    Todos os campos são opcionais para permitir atualização parcial.
    Usado no endpoint PUT /livros/{id}
    """
    titulo: Optional[str] = Field(None, min_length=1, max_length=200)
    autor: Optional[str] = Field(None, min_length=1, max_length=200)

class LivroResponse(LivroBase):
    """
    Schema para resposta de livro.
    Inclui o campo ID que é gerado automaticamente pelo banco.
    Usado nas respostas de todos os endpoints.
    
    Attributes:
        id (int): ID único do livro gerado pelo banco de dados
    """
    id: int = Field(..., description="ID único do livro", examples=[1])
    
    # Configuração Pydantic 2.0+
    model_config = ConfigDict(
        from_attributes=True,  # Permite conversão de modelos ORM
        json_schema_extra={
            "example": {
                "id": 1,
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "data_publicacao": "2008-08-01",
                "resumo": "Um guia para escrever código limpo"
            }
        }
    )

class LivroSearch(BaseModel):
    """
    Schema para busca de livros.
    Pode conter título e/ou autor para filtragem.
    Usado no endpoint POST /livros/buscar/
    
    Attributes:
        titulo (str, optional): Buscar por título (busca parcial)
        autor (str, optional): Buscar por autor (busca parcial)
    """
    titulo: Optional[str] = Field(
        None, 
        description="Buscar por título (busca parcial)",
        examples=["Python"]
    )
    autor: Optional[str] = Field(
        None, 
        description="Buscar por autor (busca parcial)",
        examples=["Silva"]
    )
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "titulo": "Python",
                "autor": "Silva"
            }
        }
    )