import os
from dotenv import load_dotenv


load_dotenv(override=True)
#Obtém a chave do Gemini que está armazenada
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
#Verifica se a chave foi encontrada.
if not GOOGLE_API_KEY:
    raise ValueError(
        "Defina GOOGLE_API_KEY no arquivo .env com uma chave do Google AI."
    )
PDF_PATH = "Manual_Escola_Aurora_Institucional.pdf"