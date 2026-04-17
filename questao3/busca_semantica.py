# busca_semantica.py
# Sistema de Busca Semântica de Documentos usando Embeddings e FAISS

"""
Este módulo implementa um sistema de busca semântica de documentos.

Funcionamento:
1. Carrega um conjunto de documentos (artigos sobre Python)
2. Gera embeddings para cada documento usando sentence-transformers
3. Armazena os embeddings em um vector store (FAISS)
4. Permite buscar documentos por similaridade semântica

Tecnologias:
- sentence-transformers: Para gerar embeddings
- FAISS: Vector store para busca por similaridade
- numpy: Para manipulação de vetores
"""

import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import os
from typing import List, Tuple

# ============================================
# DEFINIÇÃO DOS DOCUMENTOS
# ============================================

# Conjunto de documentos (artigos/posts sobre Python)
DOCUMENTOS = [
    """
    Python é uma linguagem de programação de alto nível, interpretada e orientada a objetos.
    Criada por Guido van Rossum em 1991, Python enfatiza a legibilidade do código e a 
    produtividade do desenvolvedor. A linguagem suporta múltiplos paradigmas de programação,
    incluindo programação procedural, orientada a objetos e funcional.
    """,
    
    """
    Listas em Python são estruturas de dados mutáveis que podem armazenar múltiplos elementos.
    Elas são criadas usando colchetes [] ou a função list(). Listas podem conter elementos
    de diferentes tipos e suportam operações como append(), insert(), remove() e pop().
    Você pode acessar elementos pelo índice, sendo o primeiro elemento no índice 0.
    """,
    
    """
    Dicionários em Python são estruturas de dados que armazenam pares chave-valor.
    Eles são mutáveis e permitem acesso rápido aos valores através das chaves.
    Dicionários são criados usando chaves {} ou a função dict(). Operações comuns incluem
    adicionar, modificar e remover itens usando sintaxe como dict['chave'] = valor.
    """,
    
    """
    Funções em Python são blocos de código reutilizáveis que executam uma tarefa específica.
    Elas são definidas usando a palavra-chave 'def' seguida do nome da função e parâmetros.
    Funções podem retornar valores usando 'return' ou retornar None por padrão.
    Python suporta argumentos posicionais, nomeados, padrão e *args/**kwargs.
    """,
    
    """
    List comprehension é uma forma concisa de criar listas em Python.
    A sintaxe básica é [expressão for item in iterable if condição].
    Ela permite filtrar e transformar elementos em uma única linha de código.
    Exemplos: [x**2 for x in range(10)] cria uma lista de quadrados de 0 a 9.
    """,
    
    """
    Classes em Python são o fundamento da programação orientada a objetos.
    Uma classe é um modelo que define atributos (dados) e métodos (funções).
    O método __init__ é o construtor que inicializa os atributos do objeto.
    Python suporta herança, polimorfismo e encapsulamento.
    """,
    
    """
    Tratamento de exceções em Python é feito usando try/except/finally.
    O bloco try contém código que pode gerar uma exceção.
    O bloco except captura e trata a exceção.
    O bloco finally sempre executa, independentemente de exceção.
    Você pode criar exceções personalizadas herdando de Exception.
    """,
    
    """
    Virtual environments em Python são ambientes isolados que permitem instalar
    pacotes Python sem afetar o sistema global. Eles são criados com 'python -m venv nome'
    e ativados com 'source venv/bin/activate' no Linux/Mac ou 'venv\\Scripts\\activate' no Windows.
    Isso é essencial para gerenciar dependências de projetos diferentes.
    """,
    
    """
    Pandas é uma biblioteca Python para análise de dados. Ela fornece estruturas de dados
    de alto desempenho, como DataFrame e Series, e ferramentas para manipulação de dados.
    Principais funções: read_csv(), head(), describe(), groupby(), merge(), e plot().
    Pandas é amplamente usado em ciência de dados e machine learning.
    """,
    
    """
    Flask é um micro-framework web em Python. Ele é leve, flexível e fácil de aprender.
    Flask usa decorators para definir rotas (@app.route).
    Ele suporta templates Jinja2, sessões, cookies e extensões como Flask-RESTful.
    É ideal para APIs pequenas e médias, protótipos e projetos rápidos.
    """,
    
    """
    Django é um framework web completo em Python. Ele segue o padrão MTV (Model-Template-View).
    Inclui ORM nativo, autenticação, admin automático, e segurança integrada.
    Django é usado para aplicações web grandes e complexas, como Instagram e Pinterest.
    Principais componentes: models.py, views.py, urls.py e settings.py.
    """,
    
    """
    Decorators em Python são funções que modificam o comportamento de outras funções.
    A sintaxe usa @decorator_name acima da função a ser decorada.
    Decorators são usados para adicionar funcionalidades como logging, autenticação e timing.
    Eles recebem a função original como argumento e retornam uma nova função.
    """,
    
    """
    Geradores em Python são funções que usam 'yield' para retornar valores sob demanda.
    Eles são iteradores que geram valores sob demanda, economizando memória.
    Geradores são criados usando funções com 'yield' ou expressões geradoras.
    A palavra-chave 'yield' pausa a função e retorna o valor, mantendo o estado.
    """,
    
    """
    Testes em Python são escritos usando unittest ou pytest.
    unittest é nativo e segue o padrão xUnit.
    pytest é mais moderno e requer menos código.
    Testes unitários verificam funções individuais.
    Testes de integração verificam a interação entre componentes.
    """,
    
    """
    AsyncIO é uma biblioteca Python para programação assíncrona.
    Ela permite escrever código concorrente usando 'async/await'.
    AsyncIO é ideal para I/O bound tasks como requisições HTTP e banco de dados.
    Principais conceitos: async def, await, asyncio.gather(), e asyncio.create_task().
    """
]

# ============================================
# CLASSE DO SISTEMA DE BUSCA SEMÂNTICA
# ============================================

class SistemaBuscaSemantica:
    """
    Sistema de busca semântica de documentos usando embeddings e FAISS.
    
    Atributos:
        model: Modelo de embeddings (sentence-transformers)
        index: Índice FAISS para busca de similaridade
        documentos: Lista de documentos originais
    """
    
    def __init__(self, modelo_nome: str = "paraphrase-MiniLM-L6-v2"):
        """
        Inicializa o sistema de busca semântica.
        
        Args:
            modelo_nome: Nome do modelo de embeddings a ser usado
        """
        print("🚀 Inicializando Sistema de Busca Semântica...")
        print(f"   Modelo: {modelo_nome}")
        
        # Carregar o modelo de embeddings
        # Este modelo converte texto em vetores numéricos
        self.model = SentenceTransformer(modelo_nome)
        
        # Inicializar variáveis para o índice e documentos
        self.index = None
        self.documentos = []
        
        print("✅ Sistema inicializado com sucesso!\n")
    
    def treinar(self, documentos: List[str]):
        """
        Treina o sistema com os documentos fornecidos.
        
        Args:
            documentos: Lista de strings (documentos/artigos)
        """
        print("📚 Treinando o sistema com documentos...")
        
        # Armazenar os documentos
        self.documentos = documentos
        
        # Gerar embeddings para cada documento
        # Embeddings são vetores numéricos que representam o significado do texto
        print(f"   Gerando embeddings para {len(documentos)} documentos...")
        embeddings = self.model.encode(documentos, show_progress_bar=True)
        
        # Converter para formato do numpy (necessário para FAISS)
        embeddings = np.array(embeddings).astype('float32')
        
        # Normalizar os vetores (importante para similaridade de cosseno)
        # Isso garante que vetores com magnitudes diferentes sejam comparáveis
        faiss.normalize_L2(embeddings)
        
        # Criar o índice FAISS
        # IndexFlatIP usa produto interno (similaridade de cosseno para vetores normalizados)
        dimensao = embeddings.shape[1]  # Dimensão dos vetores de embedding
        self.index = faiss.IndexFlatIP(dimensao)
        
        # Adicionar os embeddings ao índice
        self.index.add(embeddings)
        
        print(f"✅ Treinamento concluído!")
        print(f"   - {len(documentos)} documentos indexados")
        print(f"   - Dimensão dos embeddings: {dimensao}\n")
    
    def buscar(self, consulta: str, top_k: int = 3) -> List[Tuple[int, float, str]]:
        """
        Busca documentos semanticamente similares à consulta.
        
        Args:
            consulta: Texto da busca
            top_k: Número de resultados a retornar
            
        Returns:
            Lista de tuplas (índice, similaridade, documento)
        """
        if self.index is None:
            raise ValueError("O sistema ainda não foi treinado. Chame treinar() primeiro.")
        
        # Gerar embedding para a consulta
        consulta_embedding = self.model.encode([consulta], show_progress_bar=False)
        consulta_embedding = np.array(consulta_embedding).astype('float32')
        
        # Normalizar o vetor de consulta
        faiss.normalize_L2(consulta_embedding)
        
        # Buscar os k documentos mais similares
        # O índice retorna distâncias (negativas para similaridade de cosseno)
        distancias, indices = self.index.search(consulta_embedding, top_k)
        
        # Formatar os resultados
        resultados = []
        for idx, distancia in zip(indices[0], distancias[0]):
            resultados.append((idx, float(distancia), self.documentos[idx]))
        
        return resultados
    
    def salvar_indice(self, caminho: str):
        """
        Salva o índice FAISS e os documentos em disco.
        
        Args:
            caminho: Caminho base para salvar os arquivos
        """
        # Salvar índice FAISS
        faiss.write_index(self.index, f"{caminho}_index.faiss")
        
        # Salvar documentos
        with open(f"{caminho}_documentos.pkl", 'wb') as f:
            pickle.dump(self.documentos, f)
        
        print(f"✅ Índice salvo em: {caminho}_index.faiss")
        print(f"✅ Documentos salvos em: {caminho}_documentos.pkl")
    
    def carregar_indice(self, caminho: str):
        """
        Carrega o índice FAISS e os documentos do disco.
        
        Args:
            caminho: Caminho base dos arquivos salvos
        """
        # Carregar índice
        self.index = faiss.read_index(f"{caminho}_index.faiss")
        
        # Carregar documentos
        with open(f"{caminho}_documentos.pkl", 'rb') as f:
            self.documentos = pickle.load(f)
        
        print(f"✅ Índice carregado com {len(self.documentos)} documentos")


# ============================================
# FUNÇÕES DE DEMONSTRAÇÃO
# ============================================

def executar_exemplos():
    """
    Executa exemplos de busca semântica para demonstrar o funcionamento.
    """
    print("=" * 70)
    print("🔍 DEMONSTRAÇÃO: Busca Semântica de Documentos")
    print("=" * 70)
    
    # Criar e treinar o sistema
    sistema = SistemaBuscaSemantica()
    sistema.treinar(DOCUMENTOS)
    
    # Definir consultas de exemplo
    consultas = [
        "Como criar e usar listas em Python?",
        "O que são dicionários e como usá-los?",
        "Como fazer programas web com Flask?",
        "Como tratar erros e exceções?",
        "O que são geradores e como usar yield?"
    ]
    
    print("\n" + "=" * 70)
    print("📋 RESULTADOS DAS BUSCAS")
    print("=" * 70)
    
    for consulta in consultas:
        print(f"\n🔎 Consulta: \"{consulta}\"")
        print("-" * 70)
        
        resultados = sistema.buscar(consulta, top_k=2)
        
        for i, (idx, similaridade, documento) in enumerate(resultados, 1):
            # Limitar o documento para exibição (primeiras 150 caracteres)
            documento_excerpt = documento.strip()[:150].replace("\n", " ")
            print(f"\n  Resultado {i} (similaridade: {similaridade:.4f}):")
            print(f"  {documento_excerpt}...")
    
    print("\n" + "=" * 70)
    print("✅ Demonstração concluída!")
    print("=" * 70)


def modo_interativo():
    """
    Modo interativo onde o usuário pode fazer buscas.
    """
    print("=" * 70)
    print("🔍 Sistema de Busca Semântica - Modo Interativo")
    print("=" * 70)
    
    # Criar e treinar o sistema
    sistema = SistemaBuscaSemantica()
    sistema.treinar(DOCUMENTOS)
    
    print("""
📝 Instruções:
- Digite sua consulta sobre Python
- O sistema retornará os documentos mais semanticamente similares
- Digite 'sair' para encerrar
    """)
    
    while True:
        consulta = input("\n🔎 Digite sua busca: ").strip()
        
        if consulta.lower() == 'sair':
            print("\n👋 Encerrando o sistema de busca...")
            break
        
        if not consulta:
            print("⚠️  Por favor, digite uma consulta.")
            continue
        
        resultados = sistema.buscar(consulta, top_k=3)
        
        print(f"\n📊 Encontrados {len(resultados)} resultados:\n")
        
        for i, (idx, similaridade, documento) in enumerate(resultados, 1):
            print(f"  {i}. Similaridade: {similaridade:.4f}")
            print(f"     {documento.strip()[:200]}...")
            print()


# ============================================
# EXECUTAR O SCRIPT
# ============================================

if __name__ == "__main__":
    import sys
    
    # Verificar argumentos da linha de comando
    if len(sys.argv) > 1 and sys.argv[1] == "--interativo":
        modo_interativo()
    else:
        executar_exemplos()