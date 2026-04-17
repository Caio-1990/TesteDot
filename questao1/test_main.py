# test_main.py
# Testes unitários para a API de Biblioteca Virtual
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Importações do projeto
from main import app, get_db
from database import Base
from models import Livro

# ============================================
# CONFIGURAÇÃO DO BANCO DE DADOS DE TESTE
# ============================================

# Criar banco de dados SQLite em memória para testes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Criar as tabelas
Base.metadata.create_all(bind=engine)

# ============================================
# FIXTURES DO PYTEST
# ============================================

def override_get_db():
    """
    Sobrescreve a dependência get_db para usar o banco de teste.
    """
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

# Sobrescrever a dependência na aplicação
app.dependency_overrides[get_db] = override_get_db

# Criar cliente de teste
client = TestClient(app)

@pytest.fixture(scope="function")
def db_session():
    """
    Fixture que fornece uma sessão do banco de dados para testes.
    Limpa o banco após cada teste.
    """
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        # Limpar dados após cada teste
        db.query(Livro).delete()
        db.commit()
        db.close()

# ============================================
# TESTES DOS ENDPOINTS
# ============================================

class TestRaiz:
    """Testes para o endpoint raiz /"""
    
    def test_raiz_retorna_boas_vindas(self):
        """Testa se o endpoint raiz retorna mensagem de boas-vindas"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "mensagem" in data
        assert "versão" in data
        assert data["versão"] == "1.0.0"
        assert "endpoints" in data
    
    def test_health_check(self):
        """Testa o endpoint de health check"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["version"] == "1.0.0"


class TestCriarLivro:
    """Testes para criação de livros"""
    
    def test_criar_livro_com_dados_completos(self, db_session):
        """Testa criação de livro com todos os campos"""
        dados_livro = {
            "titulo": "Python para Iniciantes",
            "autor": "João Silva",
            "data_publicacao": "2024-01-15",
            "resumo": "Um guia completo para aprender Python"
        }
        
        response = client.post("/livros/", json=dados_livro)
        
        assert response.status_code == 201
        data = response.json()
        assert data["titulo"] == "Python para Iniciantes"
        assert data["autor"] == "João Silva"
        assert data["id"] is not None
    
    def test_criar_livro_com_dados_minimos(self, db_session):
        """Testa criação de livro apenas com título e autor"""
        dados_livro = {
            "titulo": "Aprenda Python",
            "autor": "Maria Santos"
        }
        
        response = client.post("/livros/", json=dados_livro)
        
        assert response.status_code == 201
        data = response.json()
        assert data["titulo"] == "Aprenda Python"
        assert data["autor"] == "Maria Santos"
    
    def test_criar_livro_sem_titulo_retorna_erro(self, db_session):
        """Testa que criação sem título retorna erro 422"""
        dados_livro = {
            "autor": "Autor Teste"
        }
        
        response = client.post("/livros/", json=dados_livro)
        
        assert response.status_code == 422
    
    def test_criar_livro_sem_autor_retorna_erro(self, db_session):
        """Testa que criação sem autor retorna erro 422"""
        dados_livro = {
            "titulo": "Livro Teste"
        }
        
        response = client.post("/livros/", json=dados_livro)
        
        assert response.status_code == 422
    
    def test_criar_livro_com_titulo_vazio_retorna_erro(self, db_session):
        """Testa que título vazio retorna erro"""
        dados_livro = {
            "titulo": "",
            "autor": "Autor Teste"
        }
        
        response = client.post("/livros/", json=dados_livro)
        
        assert response.status_code == 422


class TestListarLivros:
    """Testes para listagem de livros"""
    
    def test_listar_todos_os_livros(self, db_session):
        """Testa listagem de todos os livros"""
        # Criar alguns livros primeiro
        livro1 = Livro(titulo="Livro 1", autor="Autor 1")
        livro2 = Livro(titulo="Livro 2", autor="Autor 2")
        db_session.add(livro1)
        db_session.add(livro2)
        db_session.commit()
        
        response = client.get("/livros/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_listar_livros_vazio(self, db_session):
        """Testa listagem quando não há livros"""
        response = client.get("/livros/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 0
    
    def test_filtrar_livros_por_titulo(self, db_session):
        """Testa filtragem por título"""
        livro1 = Livro(titulo="Python Avançado", autor="Autor A")
        livro2 = Livro(titulo="Python Básico", autor="Autor B")
        livro3 = Livro(titulo="Java Básico", autor="Autor C")
        db_session.add(livro1)
        db_session.add(livro2)
        db_session.add(livro3)
        db_session.commit()
        
        response = client.get("/livros/?titulo=Python")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_filtrar_livros_por_autor(self, db_session):
        """Testa filtragem por autor"""
        livro1 = Livro(titulo="Livro A", autor="João Silva")
        livro2 = Livro(titulo="Livro B", autor="Maria Santos")
        db_session.add(livro1)
        db_session.add(livro2)
        db_session.commit()
        
        response = client.get("/livros/?autor=João")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["autor"] == "João Silva"
    
    def test_paginacao_skip(self, db_session):
        """Testa paginação com skip"""
        # Criar 5 livros
        for i in range(1, 6):
            livro = Livro(titulo=f"Livro {i}", autor=f"Autor {i}")
            db_session.add(livro)
        db_session.commit()
        
        # Pular os 2 primeiros
        response = client.get("/livros/?skip=2")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
    
    def test_paginacao_limit(self, db_session):
        """Testa paginação com limit"""
        # Criar 5 livros
        for i in range(1, 6):
            livro = Livro(titulo=f"Livro {i}", autor=f"Autor {i}")
            db_session.add(livro)
        db_session.commit()
        
        # Limitar a 3 resultados
        response = client.get("/livros/?limit=3")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
    
    def test_paginacao_skip_e_limit(self, db_session):
        """Testa paginação com skip e limit combinados"""
        # Criar 10 livros
        for i in range(1, 11):
            livro = Livro(titulo=f"Livro {i}", autor=f"Autor {i}")
            db_session.add(livro)
        db_session.commit()
        
        # Pular 3, retornar 4
        response = client.get("/livros/?skip=3&limit=4")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 4


class TestObterLivro:
    """Testes para obter livro específico"""
    
    def test_obter_livro_existente(self, db_session):
        """Testa obter um livro pelo ID"""
        livro = Livro(titulo="Livro Teste", autor="Autor Teste")
        db_session.add(livro)
        db_session.commit()
        db_session.refresh(livro)
        
        response = client.get(f"/livros/{livro.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["titulo"] == "Livro Teste"
    
    def test_obter_livro_inexistente(self, db_session):
        """Testa obter livro com ID inválido"""
        response = client.get("/livros/999")
        
        assert response.status_code == 404
        data = response.json()
        assert "não encontrado" in data["detail"].lower()


class TestAtualizarLivro:
    """Testes para atualização de livros"""
    
    def test_atualizar_livro_existente(self, db_session):
        """Testa atualizar um livro existente"""
        livro = Livro(titulo="Título Antigo", autor="Autor Antigo")
        db_session.add(livro)
        db_session.commit()
        db_session.refresh(livro)
        
        novos_dados = {
            "titulo": "Título Novo",
            "autor": "Autor Novo"
        }
        
        response = client.put(f"/livros/{livro.id}", json=novos_dados)
        
        assert response.status_code == 200
        data = response.json()
        assert data["titulo"] == "Título Novo"
        assert data["autor"] == "Autor Novo"
    
    def test_atualizar_livro_inexistente(self, db_session):
        """Testa atualizar livro inexistente"""
        novos_dados = {
            "titulo": "Título Novo",
            "autor": "Autor Novo"
        }
        
        response = client.put("/livros/999", json=novos_dados)
        
        assert response.status_code == 404


class TestExcluirLivro:
    """Testes para exclusão de livros"""
    
    def test_excluir_livro_existente(self, db_session):
        """Testa excluir um livro existente"""
        livro = Livro(titulo="Livro para Excluir", autor="Autor")
        db_session.add(livro)
        db_session.commit()
        db_session.refresh(livro)
        livro_id = livro.id
        
        response = client.delete(f"/livros/{livro_id}")
        
        assert response.status_code == 204
        
        # Verificar que foi realmente excluído
        verificar = db_session.query(Livro).filter(Livro.id == livro_id).first()
        assert verificar is None
    
    def test_excluir_livro_inexistente(self, db_session):
        """Testa excluir livro inexistente"""
        response = client.delete("/livros/999")
        
        assert response.status_code == 404


class TestBuscarLivros:
    """Testes para busca de livros via JSON"""
    
    def test_buscar_por_titulo(self, db_session):
        """Testa busca por título usando JSON"""
        livro = Livro(titulo="Python Master", autor="Autor")
        db_session.add(livro)
        db_session.commit()
        
        response = client.post("/livros/buscar/", json={"titulo": "Python"})
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
    
    def test_buscar_por_autor(self, db_session):
        """Testa busca por autor usando JSON"""
        livro = Livro(titulo="Livro", autor="João Silva")
        db_session.add(livro)
        db_session.commit()
        
        response = client.post("/livros/buscar/", json={"autor": "João"})
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
    
    def test_buscar_sem_filtros(self, db_session):
        """Testa busca sem filtros retorna todos"""
        livro1 = Livro(titulo="Livro 1", autor="Autor 1")
        livro2 = Livro(titulo="Livro 2", autor="Autor 2")
        db_session.add(livro1)
        db_session.add(livro2)
        db_session.commit()
        
        response = client.post("/livros/buscar/", json={})
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_buscar_com_titulo_e_autor(self, db_session):
        """Testa busca combinando título e autor"""
        livro1 = Livro(titulo="Python Avançado", autor="João Silva")
        livro2 = Livro(titulo="Python Básico", autor="Maria Santos")
        livro3 = Livro(titulo="Java Avançado", autor="João Silva")
        db_session.add_all([livro1, livro2, livro3])
        db_session.commit()
        
        # Buscar Python do João Silva
        response = client.post("/livros/buscar/", json={
            "titulo": "Python",
            "autor": "João"
        })
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["titulo"] == "Python Avançado"