# Questão 2: Chatbot com Langchain e LLM

## 📖 Descrição
Chatbot que utiliza **Langchain** e **GPT-4 da OpenAI** para responder perguntas sobre programação em Python.

## 🛠️ Tecnologias Utilizadas

- **Langchain**: Framework para gerenciamento de fluxos de conversação com LLMs
- **OpenAI GPT-4**: Modelo de linguagem da OpenAI
- **python-dotenv**: Gerenciamento de variáveis de ambiente

## ⚠️ Pré-requisitos

Para executar este chatbot, você precisa de:

1. **Conta na OpenAI**: Crie em https://platform.openai.com/
2. **API Key**: Gere uma chave de API na seção "API keys"
3. **Créditos**: Tenha créditos disponíveis na sua conta OpenAI

## 🚀 Como Executar

### 1. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar a API Key

Crie um arquivo `.env` na pasta `questao2`:

```env
OPENAI_API_KEY=sk-sua_chave_aqui_aqui_aqui
```

> 💡 **Dica**: Copie o arquivo `.env.example` e renomeie para `.env`, depois insira sua chave.

### 3. Executar o chatbot em modo interativo
```bash
python chatbot.py
```

### 4. Executar os exemplos automaticamente
```bash
python chatbot.py --exemplos
```

## 💡 Exemplos de Uso

### Modo interativo
```
🤖 Chatbot Python - Langchain + GPT-4

❓ Sua pergunta: Como criar uma lista em Python?

✅ Resposta:
Em Python, você pode criar uma lista de várias maneiras. Uma lista é uma 
coleção ordenada e mutável de itens que são separados por vírgulas e 
delimitados por colchetes [].

Aqui estão alguns exemplos:

1. Criar uma lista vazia:
   lista_vazia = []

2. Criar uma lista com alguns itens:
   lista = ['maçã', 'banana', 'cereja']

3. Criar uma lista usando a função list():
   lista = list(('maçã', 'banana', 'cereja'))

4. Criar uma lista usando list comprehension:
   lista = [i for i in range(10)]

Os itens da lista não precisam ser do mesmo tipo...
```

### Perguntas que você pode fazer:
- "Como criar uma lista em Python?"
- "O que é uma função em Python?"
- "Como fazer um loop for em Python?"
- "O que são dicionários em Python?"
- "Como tratar erros em Python?"
- "O que é list comprehension?"
- "Como importar módulos em Python?"
- "Qual a diferença entre lista e tupla?"

## 📁 Estrutura dos Arquivos

```
questao2/
├── chatbot.py        # Código principal do chatbot
├── .env.example      # Exemplo de configuração
├── requirements.txt  # Dependências do projeto
└── README.md         # Esta documentação
```

## 🔧 Como o Código Funciona

### 1. Configuração do LLM
```python
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    max_tokens=1000,
    api_key=OPENAI_API_KEY
)
```

### 2. Definição do Prompt do Sistema
O prompt define a "personalidade" do chatbot:
- Especializado em Python
- Paciente e explicativo
- Fornece exemplos de código

### 3. Fluxo de Conversa
```
Usuário → Prompt Template → LLM (GPT-4) → Resposta
```

### 4. Função Principal
```python
def responder_pergunta(pergunta: str) -> str:
    chain = prompt_template | llm
    resposta = chain.invoke({"pergunta": pergunta})
    return resposta.content
```

## 📝 Notas Importantes

- **Custo**: Cada chamada à API consome créditos. Monitore seu uso!
- **Limites**: O GPT-4 tem limites de tokens por requisição
- **Latência**: Respostas podem levar alguns segundos
- **Erros**: Trate erros de API adequadamente

## 🔒 Segurança

- **Nunca compartilhe** sua API Key publicamente
- **Use variáveis de ambiente** para armazenar chaves sensíveis
- **Não commit** arquivos com chaves reais no Git