# Questão 3: Busca Semântica com Embeddings e FAISS

## 📖 Descrição
Sistema de busca semântica de documentos que utiliza **embeddings** e **FAISS** para encontrar documentos relevantes com base na similaridade semântica, indo além da busca tradicional por palavras-chave.

## 🛠️ Tecnologias Utilizadas

- **sentence-transformers**: Biblioteca para gerar embeddings de texto
- **FAISS**: Vector store para busca eficiente por similaridade
- **numpy**: Manipulação de vetores numéricos
- **PyTorch**: Backend para os modelos de embeddings

## 🚀 Como Executar

### 1. Instalar as dependências
```bash
pip install -r requirements.txt
```

> ⚠️ **Nota**: A primeira execução pode demorar alguns minutos pois o modelo de embeddings (~90MB) será baixado automaticamente.

### 2. Executar a demonstração automática
```bash
python busca_semantica.py
```

### 3. Executar em modo interativo
```bash
python busca_semantica.py --interativo
```

## 💡 Como Funciona

### 1. Geração de Embeddings

```
Texto → Sentence Transformer → Vetor Numérico (Embedding)
```

O modelo `paraphrase-MiniLM-L6-v2` converte cada documento em um vetor de 384 dimensões que representa semanticamente o texto.

### 2. Armazenamento no FAISS

```
Embeddings → FAISS Index → Busca Rápida por Similaridade
```

FAISS (Facebook AI Similarity Search) é uma biblioteca para busca eficiente de vetores similares.

### 3. Busca Semântica

```
Consulta → Embedding → FAISS Search → Documentos Mais Similares
```

## 📊 Exemplos de Consultas e Resultados

O sistema utiliza **Similaridade de Cosseno** (após normalização L2).

### Exemplo 1: "Como criar e usar listas em Python?"

**Resultado 1** (similaridade: 0.7088):
> List comprehension é uma forma concisa de criar listas em Python. A sintaxe básica é [expressão for item in iterable if condição]...

**Resultado 2** (similaridade: 0.6759):
> Listas em Python são estruturas de dados mutáveis que podem armazenar múltiplos elementos. Elas são criadas usando colchetes [] ou a função list()...

### Exemplo 2: "Como fazer programas web com Flask?"

**Resultado 1** (similaridade: 0.6770):
> Flask é um micro-framework web em Python. Ele é leve, flexível e fácil de aprender. Flask usa decorators para definir rotas (@app.route)...

**Resultado 2** (similaridade: 0.3459):
> Django é um framework web completo em Python. Ele segue o padrão MTV (Model-Template-View)...

### Exemplo 3: "O que são geradores e como usar yield?"

**Resultado 1** (similaridade: 0.6895):
> Geradores em Python são funções que usam 'yield' para retornar valores sob demanda. Eles são iteradores que geram valores sob demanda, economizando memória...

> 💡 **Interpretação dos scores**: Valores acima de 0.6 indicam alta relevância semântica.

## 📁 Estrutura dos Arquivos

```
questao3/
├── busca_semantica.py   # Código principal do sistema
├── requirements.txt     # Dependências do projeto
└── README.md            # Esta documentação
```

## 🔧 Detalhes Técnicos

### Modelo de Embeddings
- **Modelo**: `paraphrase-MiniLM-L6-v2`
- **Dimensão**: 384
- **Provider**: Hugging Face

### Vector Store
- **Tipo**: FAISS IndexFlatIP
- **Métrica**: Produto interno (similaridade de cosseno para vetores normalizados)

### Processo de Indexação
1. Cada documento é convertido em embedding
2. Os embeddings são normalizados (L2)
3. Os vetores são adicionados ao índice FAISS

### Processo de Busca
1. A consulta é convertida em embedding
2. O embedding da consulta é normalizado
3. FAISS retorna os k documentos mais similares

## 📝 Notas Importantes

### Primeira Execução
- **Download do modelo**: ~90MB (automático na primeira vez)
- **Tempo estimado**: 2-5 minutos (download) + 10 segundos (processamento)
- **Cache local**: Modelo fica salvo em `~/.cache/huggingface/`
- **Execuções seguintes**: Instantâneas (sem download)

### Memória e Performance
- **Uso de RAM**: ~500MB
- **Velocidade**: ~10-20 segundos para indexar 15 documentos
- **Precisão**: Modelo MiniLM é rápido mas menos preciso que modelos maiores

### Idioma
- O modelo funciona **melhor em inglês**
- Funciona **razoavelmente em português**
- Para máxima precisão em português, considere modelos específicos

## ⚠️ Solução de Problemas

### Erro: "getaddrinfo failed" ou problemas de conexão

Se houver erro ao baixar o modelo:

**Solução 1: Usar DNS público**
- Configure DNS 8.8.8.8 (Google) nas configurações de rede
- Windows: Configurações → Rede → Adaptador → Propriedades → IPv4 → DNS

**Solução 2: Usar outra rede**
- Conectar em WiFi diferente
- Usar hotspot do celular (4G/5G)
- Tentar em outro local

**Solução 3: Desativar firewall temporariamente**
- Alguns firewalls corporativos bloqueiam Hugging Face
- Desative temporariamente para fazer o download inicial

### Erro: "No module named 'sentence_transformers'"

```bash
# Instalar dependências novamente
pip install -r requirements.txt
```