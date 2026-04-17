# Questão 1: API de Biblioteca Virtual

## 📚 Descrição
API para gerenciamento de livros em uma biblioteca virtual, desenvolvida com **FastAPI** e **SQLite**.

## 🚀 Como Executar

### 1. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 2. Iniciar o servidor
```bash
python main.py
```
O servidor estará disponível em: `http://localhost:8000`

### 3. Acessar a documentação interativa
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 📋 Endpoints Disponíveis

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Retorna mensagem de boas-vindas |
| POST | `/livros/` | Cadastrar novo livro |
| GET | `/livros/` | Listar todos os livros (com filtros) |
| GET | `/livros/{id}` | Obter livro específico |
| PUT | `/livros/{id}` | Atualizar livro |
| DELETE | `/livros/{id}` | Excluir livro |
| POST | `/livros/buscar/` | Buscar livros por título/autor |

## 💡 Exemplos de Uso

### Cadastrar um livro
```json
POST /livros/
{
    "titulo": "Python para Iniciantes",
    "autor": "João Silva",
    "data_publicacao": "2024-01-15",
    "resumo": "Um guia completo para aprender Python"
}
```

### Buscar livros por título
```
GET /livros/?titulo=Python
```

### Buscar livros por autor
```
GET /livros/?autor=João
```

## 🧪 Executar os Testes

```bash
pytest test_main.py -v
```

## 📁 Estrutura dos Arquivos

```
questao1/
├── main.py        # Arquivo principal da API
├── database.py    # Configuração do banco de dados
├── models.py      # Modelos do banco de dados
├── schemas.py     # Schemas de validação Pydantic
├── test_main.py   # Testes unitários
├── requirements.txt
└── README.md
```

## 🔧 Tecnologias Utilizadas

- **FastAPI**: Framework web moderno e rápido
- **SQLAlchemy**: ORM para manipulação do banco de dados
- **Pydantic**: Validação de dados
- **SQLite**: Banco de dados leve e sem configuração
- **pytest**: Framework de testes