# chatbot.py
# Chatbot para responder perguntas sobre Python usando Langchain e OpenAI

import os
from dotenv import load_dotenv

# ============================================
# CONFIGURAÇÃO DA API DA OPENAI
# ============================================

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Obter a chave da API do ambiente
# IMPORTANTE: Você precisa ter uma chave da API da OpenAI
# Crie um arquivo .env com a sua chave: OPENAI_API_KEY=sua_chave_aqui
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    print("=" * 60)
    print("⚠️  ATENÇÃO: Chave da API não encontrada!")
    print("=" * 60)
    print("""
Para usar este chatbot, você precisa:

1. Criar uma conta em https://platform.openai.com/
2. Gerar uma chave de API (API Key)
3. Criar um arquivo .env na pasta questao2 com o conteúdo:
   
   OPENAI_API_KEY=sua_chave_aqui_aqui

4. Instalar as dependências:
   pip install -r requirements.txt
    """)
    print("=" * 60)
    exit(1)

# ============================================
# IMPORTAÇÕES DO LANGCHAIN
# ============================================

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

# ============================================
# CONFIGURAÇÃO DO MODELO LLM
# ============================================

# Criar o modelo de chat usando GPT-4
# temperature=0.7 significa que as respostas serão criativas mas ainda precisas
llm = ChatOpenAI(
    model="gpt-4",           # Usar GPT-4
    temperature=0.7,         # Nível de criatividade (0 = preciso, 1 = criativo)
    max_tokens=1000,         # Máximo de tokens na resposta
    api_key=OPENAI_API_KEY   # Chave da API
)

# ============================================
# DEFINIÇÃO DO PROMPT DO SISTEMA
# ============================================

# Este prompt define como o chatbot deve se comportar
system_prompt = """Você é um assistente de programação especializado em Python.

Suas características:
- Você é paciente e explicativo
- Fornece exemplos de código quando apropriado
- Explica conceitos de forma clara e acessível
- Quando mostra código, usa formatação adequada
- Se a pergunta não for sobre Python, redireciona educadamente
- Nunca inventa código que não existe ou não funciona

Responda sempre em português brasileiro."""

# Criar o template de prompt (CORRIGIDO)
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{pergunta}")  # A pergunta do usuário será inserida aqui
])

# ============================================
# FUNÇÃO PRINCIPAL DO CHATBOT
# ============================================

def responder_pergunta(pergunta: str) -> str:
    """
    Função que recebe uma pergunta sobre Python e retorna a resposta.
    
    Args:
        pergunta: A pergunta do usuário sobre Python
        
    Returns:
        A resposta do chatbot
    """
    # Criar a chain: prompt + LLM (CORRIGIDO)
    chain = prompt_template | llm
    
    # Invocar a chain com a pergunta
    resposta = chain.invoke({"pergunta": pergunta})
    
    # Retornar o conteúdo da resposta
    return resposta.content

# ============================================
# EXEMPLOS DE PERGUNTAS PRÉ-DEFINIDAS
# ============================================

EXEMPLOS_PERGUNTAS = [
    "Como criar uma lista em Python?",
    "O que é uma função em Python?",
    "Como fazer um loop for em Python?",
    "O que são dicionários em Python?",
    "Como tratar erros em Python?",
    "O que é list comprehension?",
    "Como importar módulos em Python?",
    "Qual a diferença entre lista e tupla?",
]

# ============================================
# INTERFACE DE INTERAÇÃO
# ============================================

def iniciar_chatbot():
    """
    Inicia o chatbot em modo interativo.
    O usuário pode digitar perguntas e receber respostas.
    """
    print("=" * 60)
    print("🤖 Chatbot Python - Langchain + GPT-4")
    print("=" * 60)
    print("""
Este chatbot responde perguntas sobre programação em Python.
Digite 'sair' para encerrar ou 'exemplos' para ver perguntas de exemplo.
    """)
    print("=" * 60)
    
    while True:
        # Receber input do usuário
        pergunta = input("\n❓ Sua pergunta: ").strip()
        
        # Verificar se o usuário quer sair
        if pergunta.lower() == 'sair':
            print("\n👋 Obrigado por usar o chatbot! Até mais!")
            break
        
        # Verificar se quer ver exemplos
        if pergunta.lower() == 'exemplos':
            print("\n📋 Exemplos de perguntas que você pode fazer:")
            for i, exemplo in enumerate(EXEMPLOS_PERGUNTAS, 1):
                print(f"  {i}. {exemplo}")
            continue
        
        # Verificar se a pergunta está vazia
        if not pergunta:
            print("⚠️  Por favor, digite uma pergunta.")
            continue
        
        # Obter resposta do chatbot
        print("\n🤔 Pensando...")
        try:
            resposta = responder_pergunta(pergunta)
            print(f"\n✅ Resposta:\n{resposta}")
        except Exception as e:
            print(f"\n❌ Erro ao obter resposta: {str(e)}")

def executar_exemplos():
    """
    Executa automaticamente exemplos de perguntas e respostas.
    Útil para demonstrar o funcionamento do chatbot.
    """
    print("=" * 60)
    print("📚 Executando exemplos de perguntas e respostas")
    print("=" * 60)
    
    for i, pergunta in enumerate(EXEMPLOS_PERGUNTAS[:3], 1):  # Primeiros 3 exemplos
        print(f"\n{'='*60}")
        print(f"Exemplo {i}: {pergunta}")
        print("=" * 60)
        
        print("🤔 Perguntando ao chatbot...")
        try:
            resposta = responder_pergunta(pergunta)
            print(f"\n✅ Resposta:\n{resposta}")
        except Exception as e:
            print(f"\n❌ Erro: {str(e)}")
        
        print("-" * 60)

# ============================================
# EXECUTAR O SCRIPT
# ============================================

if __name__ == "__main__":
    import sys
    
    # Verificar argumentos da linha de comando
    if len(sys.argv) > 1 and sys.argv[1] == "--exemplos":
        # Executar modo de demonstração
        executar_exemplos()
    else:
        # Iniciar modo interativo
        iniciar_chatbot()