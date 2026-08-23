# Assistente Virtual da Escola Aurora

## Descrição do projeto

Este projeto implementa um agente de Inteligência Artificial capaz de responder perguntas com base no conteúdo do Manual Institucional da Escola Aurora.

A solução utiliza uma arquitetura de **RAG (Retrieval-Augmented Generation)**. O conteúdo do documento é processado, dividido em partes menores, transformado em embeddings e armazenado em um vector store. Quando o usuário realiza uma pergunta, o sistema busca os trechos mais relevantes do documento e os utiliza como contexto para que o modelo de linguagem gere a resposta.

O objetivo é criar uma assistente virtual capaz de responder dúvidas relacionadas às informações institucionais da Escola Aurora, reduzindo a dependência do conhecimento geral do modelo e mantendo as respostas fundamentadas na documentação fornecida.

---

## Funcionalidades

A assistente é capaz de responder perguntas relacionadas a:

* Regulamento do estudante
* Direitos e deveres dos alunos
* Matrícula, acesso e permanência
* Avaliações e conclusão
* Política de reembolso
* Cursos e áreas de formação
* Certificação
* Guia de utilização da plataforma
* Programa de bolsas
* Programa de afiliados
* Suporte e canais de atendimento
* Privacidade e segurança
* Conduta acadêmica
* Acessibilidade
* Outras informações presentes na documentação institucional

Quando uma informação não é encontrada no documento, o agente é orientado a informar que não encontrou a resposta na documentação, evitando a criação de informações sem base documental.

---

## Arquitetura da solução

O projeto segue um fluxo de RAG composto pelas seguintes etapas:

1. O `PyPDFLoader` realiza a leitura do Manual Institucional da Escola Aurora.
2. O conteúdo do PDF é dividido em chunks utilizando `RecursiveCharacterTextSplitter`.
3. Os chunks são transformados em embeddings utilizando o modelo de embeddings do Gemini.
4. Os embeddings são armazenados em um `InMemoryVectorStore`.
5. Um `Retriever` realiza a busca semântica pelos trechos mais relevantes.
6. A busca documental é disponibilizada ao agente por meio de uma Tool.
7. O agente LangChain utiliza o Gemini para interpretar a pergunta, consultar a documentação e gerar a resposta.
8. A resposta final é apresentada ao usuário no terminal.

---

## Estrutura do projeto

One-Alura-Challenge/
│
├── agente.py
├── config.py
├── embedding.py
├── main.py
├── pdf_loader.py
├── retriever.py
├── tools.py
│
├── Manual_Escola_Aurora_Institucional.pdf
│
├── .env
├── .gitignore
└── requirements.txt

### `main.py`

Ponto de entrada da aplicação. Inicializa os componentes e gerencia a interação com o usuário.

### `agente.py`

Responsável pela criação e configuração do agente LangChain e pelo comportamento da assistente.

### `config.py`

Centraliza as configurações utilizadas pela aplicação, incluindo a API Key e os caminhos dos arquivos.

### `pdf_loader.py`

Responsável pela leitura e carregamento do documento PDF.

### `embedding.py`

Responsável pela configuração do modelo de embeddings e do armazenamento vetorial.

### `retriever.py`

Responsável pela criação do mecanismo de recuperação dos trechos relevantes do documento.

### `tools.py`

Contém as ferramentas disponibilizadas ao agente, incluindo a ferramenta responsável pela busca na documentação.

---

## Tecnologias utilizadas

### Python

Linguagem utilizada para desenvolvimento da aplicação.

### LangChain

Framework utilizado para construção do agente, gerenciamento das ferramentas e integração dos componentes de RAG.

### Google Gemini

Modelo de linguagem utilizado para gerar as respostas da assistente.

Modelo utilizado:

gemini-3.1-flash-lite

### Google Generative AI Embeddings

Utilizado para transformar textos em representações vetoriais e permitir a busca semântica.

### PyPDF / PyPDFLoader

Utilizado para realizar a leitura e extração do conteúdo do PDF.

### RecursiveCharacterTextSplitter

Utilizado para dividir o conteúdo do documento em chunks menores.

Configuração utilizada:

chunk_size = 1000
chunk_overlap = 200

### InMemoryVectorStore

Utilizado para armazenar os embeddings durante a execução da aplicação.

### python-dotenv

Utilizado para carregar a API Key a partir do arquivo `.env`.

---

## Requisitos

Para executar o projeto, é necessário ter instalado:

* Python 3.10 ou superior
* VS Code ou outra IDE
* Uma API Key do Google Gemini
* Git, caso o projeto seja obtido por meio de um repositório

---

## Instalação

Clone o repositório:


git clone https://github.com/brunocparaujo-alt/One_Alura_Challenge.git


Entre na pasta:

cd One-Alura-Challenge

Instale as dependências:

pip install -r requirimentos.txt

---

## Configuração da API Key

Crie um arquivo chamado `.env` na raiz do projeto:


GOOGLE_API_KEY=CHAVE_API


A chave da API não deve ser colocada diretamente no código-fonte.

O arquivo `.env` deve estar listado no `.gitignore` para evitar seu envio ao repositório.

Exemplo de `.gitignore`:

`.env
__pycache__/
.venv/
*.pyc`

---

## Execução

Após instalar as dependências e configurar a API Key, execute:

`python main.py`

O sistema carregará o documento, criará os chunks, configurará os embeddings e inicializará o agente.

Depois disso, será possível realizar perguntas diretamente pelo terminal.

Para encerrar a aplicação:

`sair`

---

## Documento utilizado

A base de conhecimento utilizada pela aplicação é:

`Manual_Escola_Aurora_Institucional.pdf`

O documento contém informações institucionais relacionadas a regulamentos, matrícula, avaliações, reembolso, certificação, plataforma, bolsas, afiliados, suporte, privacidade e outras políticas acadêmicas.

---

## Exemplos de perguntas

### Pergunta

`Qual é a missão da Escola Aurora?`

### Resposta esperada

A missão da Escola Aurora é promover aprendizagem de qualidade, com tecnologia, acompanhamento humano e materiais claros, ajudando cada estudante a transformar conhecimento em autonomia, repertório e resultados concretos.

---

### Pergunta

`Quais são os direitos dos estudantes?`

### Resposta esperada

De acordo com o manual institucional da Escola Aurora, os estudantes possuem os seguintes direitos:

*   Acessar os conteúdos e serviços contratados durante o período de vigência da matrícula;
*   Receber informações sobre objetivos, calendário, avaliações, requisitos de conclusão e certificação;
*   Solicitar suporte acadêmico, técnico e financeiro pelos canais oficiais;
*   Ter seus dados pessoais tratados de acordo com a legislação aplicável e as políticas institucionais;
*   Receber feedback em atividades que prevejam avaliação ou acompanhamento;
*   Recorrer de decisões acadêmicas ou disciplinares nos canais e prazos definidos.

---

### Pergunta

`Quais são os canais de suporte da escola?`

### Resposta esperada

A Escola Aurora disponibiliza os seguintes canais de suporte, cada um destinado a assuntos específicos:

*   **Central do Estudante:** Para dúvidas acadêmicas e solicitações gerais.
*   **Suporte Técnico (suporte@escolaaurora.edu.br):** Para questões de acesso, login, problemas com áudio/vídeo e erros na plataforma.
*   **Financeiro (financeiro@escolaaurora.edu.br):** Para pagamentos, reembolsos e notas fiscais.
*   **Canal de Segurança (seguranca@escolaaurora.edu.br):** Para suspeitas de invasão, fraude ou exposição de conta.
*   **Tutoria:** Para questões sobre conteúdo, atividades e orientações de estudo (atendimento conforme agenda da turma).
*   **Bolsas (bolsas@escolaaurora.edu.br):** Para assuntos relacionados a editais, inscrições e manutenção de bolsas.
*   **Aurora Parceiros (parceiros@escolaaurora.edu.br):** Para questões de afiliados, links e comissões.

---

### Pergunta fora da documentação

`Qual é o salário dos professores da Escola Aurora?`

### Resposta esperada

Não encontrei essa informação na documentação institucional
da Escola Aurora.

---

## RAG

O projeto utiliza o conceito de Retrieval-Augmented Generation.

O processo funciona da seguinte maneira:

1. O documento é carregado e dividido em chunks.
2. Cada chunk é transformado em um embedding.
3. Os embeddings são armazenados em um vector store.
4. A pergunta do usuário também é utilizada para realizar uma busca semântica.
5. Os chunks mais relevantes são recuperados.
6. Esses trechos são utilizados como contexto para o Gemini.
7. O modelo gera uma resposta baseada no contexto recuperado.

Essa arquitetura permite utilizar documentos próprios como fonte de conhecimento para uma aplicação de Inteligência Artificial.

---

## Segurança

Algumas boas práticas adotadas no projeto:

* API Key armazenada no `.env`
* `.env` incluído no `.gitignore`
* Não armazenar credenciais diretamente no código
* Utilização da documentação como fonte de contexto
* Orientação para o agente não inventar informações ausentes no documento

---

## Objetivo do projeto

Este projeto foi desenvolvido como uma aplicação prática para estudar e aplicar conceitos de:

* Python
* Inteligência Artificial Generativa
* LLMs
* APIs de modelos de linguagem
* LangChain
* RAG
* Embeddings
* Busca semântica
* Vector Stores
* Retrievers
* Agents
* Tools
* Engenharia de prompts

O objetivo final é demonstrar como um documento institucional pode ser transformado em uma base de conhecimento consultável por um agente de Inteligência Artificial.

Codigo em Funcionamento
<img width="1919" height="985" alt="image" src="https://github.com/user-attachments/assets/78ba0996-129a-4aef-ac23-c0019e4b644c" />
