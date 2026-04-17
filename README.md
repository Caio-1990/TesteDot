# Prova Técnica - Desenvolvedor IA/RAG

Repositório contendo a implementação completa das 3 questões da prova técnica para **Desenvolvedor Backend com Foco em IA** na **Dot Group**.

## 📋 Estrutura do Projeto

### Questão 1: API de Biblioteca Virtual
- **Tecnologia**: FastAPI + SQLAlchemy + SQLite
- **Funcionalidades**: CRUD completo, busca por título/autor, paginação
- **Testes**: 24 testes unitários (100% de cobertura)
- **Documentação**: Swagger automático em `/docs`

[📁 Ver código →](./questao1)

### Questão 2: Chatbot com IA Generativa
- **Tecnologia**: Langchain + OpenAI GPT-4
- **Funcionalidades**: Chatbot Python tutor, modo interativo e demo
- **Modelo**: GPT-4 via OpenAI API
- **Interface**: CLI com comandos especiais

[📁 Ver código →](./questao2)

### Questão 3: Busca Semântica
- **Tecnologia**: sentence-transformers + FAISS
- **Funcionalidades**: Busca por similaridade semântica
- **Modelo**: paraphrase-MiniLM-L6-v2 (384D)
- **Métrica**: Similaridade de cosseno

[📁 Ver código →](./questao3)

## 🚀 Como Executar

Cada questão possui seu próprio `README.md` com instruções detalhadas de instalação e execução.

```bash
# Instalar dependências de cada questão
cd questao1 && pip install -r requirements.txt
cd questao2 && pip install -r requirements.txt
cd questao3 && pip install -r requirements.txt
```

## 🛠️ Tecnologias Utilizadas

- Python 3.14
- FastAPI
- Langchain
- OpenAI GPT-4
- sentence-transformers
- FAISS
- SQLAlchemy
- Pydantic

## 📊 Resumo dos Resultados

| Questão | Status | Testes | Destaques |
|---------|--------|--------|-----------|
| 1 - API FastAPI | ✅ | 24/24 | CRUD + Paginação + Zero Warnings |
| 2 - Chatbot Langchain | ✅ | Funcional | GPT-4 + System Prompt + Modo Demo |
| 3 - Busca FAISS | ✅ | Funcional | Embeddings + Similaridade 0.7+ |

## 👤 Autor

**Caio Rodrigues da Silva**
- GitHub: [@Caio-1990](https://github.com/Caio-1990)

## 📄 Licença

Este projeto foi desenvolvido como parte de um processo seletivo.