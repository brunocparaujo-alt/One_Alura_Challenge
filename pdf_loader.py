from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore


def carregar_pdf(caminho_pdf: str):
    """
    Abre o PDF e transforma cada página em um Document
    do LangChain.
    """

    #Cria o loader apontando para o PDF.
    loader = PyPDFLoader(caminho_pdf)
    #lazy_load() entrega os documentos gradualmente.
    #Neste caso, cada página é transformada em um Document.
    documentos = []

    for documento in loader.lazy_load():
        documentos.append(documento)    
    return documentos

def criar_chunks(documentos):
    """
    Divide os documentos em pedaços menores para que
    possamos fazer uma busca semântica eficiente.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    #Divide os documentos.
    chunks = splitter.split_documents(documentos)
    return chunks

def criar_vector_store(chunks, embeddings):
    """
    Cria um vector store em memória contendo os chunks
    do documento.
    """

    vector_store = InMemoryVectorStore.from_documents(
        chunks,
        embedding=embeddings
    )
    return vector_store

def perguntar_agente(agent, pergunta: str) -> str:
    """
    Envia uma pergunta para o agente e devolve
    somente a resposta final.
    """
    #Envia a mensagem para o agente.
    resultado = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": pergunta
                }
            ]
        }
    )
    resposta = resultado["messages"][-1]

    return resposta.text