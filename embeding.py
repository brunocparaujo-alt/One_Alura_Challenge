from langchain_google_genai import GoogleGenerativeAIEmbeddings
from config import GOOGLE_API_KEY


def criar_embeddings():
    """
    Cria o modelo responsável por transformar textos
    em vetores numéricos.
    """
    if not GOOGLE_API_KEY:
        raise ValueError(
            "Defina GOOGLE_API_KEY no arquivo .env para gerar os embeddings."
        )
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=GOOGLE_API_KEY,
    )

    return embeddings