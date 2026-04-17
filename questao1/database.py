# database.py
# Configuração do banco de dados SQLite
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# URL de conexão com o banco de dados SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./biblioteca.db"

# Criar o motor do banco de dados
# connect_args={"check_same_thread": False} é necessário para SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False}
)

# Criar a sessão do banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para os modelos (SQLAlchemy 2.0+)
class Base(DeclarativeBase):
    """
    Classe base para todos os modelos do banco de dados.
    Usando o novo padrão DeclarativeBase do SQLAlchemy 2.0+
    """
    pass

# Função para obter a sessão do banco de dados
def get_db():
    """
    Função geradora que fornece uma sessão do banco de dados.
    Usada como dependência nas rotas da API.
    
    Yields:
        Session: Sessão ativa do banco de dados
        
    Exemplo:
        @app.get("/livros/")
        def listar_livros(db: Session = Depends(get_db)):
            return db.query(Livro).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()