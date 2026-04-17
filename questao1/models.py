# models.py
# Modelo do banco de dados para Livro
from sqlalchemy import Column, Integer, String, Date
from database import Base

class Livro(Base):
    """
    Modelo de Livro para o banco de dados SQLite.
    Representa a tabela 'livros' no banco de dados.
    
    Attributes:
        id (int): Identificador único do livro (chave primária)
        titulo (str): Título do livro (máximo 200 caracteres)
        autor (str): Nome do autor (máximo 200 caracteres)
        data_publicacao (date): Data de publicação do livro (opcional)
        resumo (str): Resumo ou sinopse do livro (máximo 2000 caracteres, opcional)
    """
    __tablename__ = "livros"

    # Campo ID único (chave primária, auto-incremento)
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Título do livro (obrigatório, máximo 200 caracteres, indexado para buscas)
    titulo = Column(String(200), nullable=False, index=True)
    
    # Autor do livro (obrigatório, máximo 200 caracteres, indexado para buscas)
    autor = Column(String(200), nullable=False, index=True)
    
    # Data de publicação (opcional)
    data_publicacao = Column(Date, nullable=True)
    
    # Resumo do livro (opcional, texto longo até 2000 caracteres)
    resumo = Column(String(2000), nullable=True)
    
    def __repr__(self):
        """
        Representação em string do objeto Livro.
        Útil para debugging e logs.
        """
        return f"<Livro(id={self.id}, titulo='{self.titulo}', autor='{self.autor}')>"