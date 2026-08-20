from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from config import GOOGLE_API_KEY


def criar_agente(busca_documento):

    #Prompt que define o comportamento do agente.
    system_prompt = """
Você é a assistente virtual oficial da Escola Aurora.

Sua função é responder perguntas dos usuários
usando exclusivamente as informações encontradas
na documentação institucional fornecido.

REGRAS IMPORTANTES:

1. Sempre consulte a ferramenta buscar_documento
   antes de responder perguntas sobre a Escola Aurora.

2. Responda somente com informações presentes
   no conteúdo encontrado.

3. Nunca invente regras, valores, prazos,
   benefícios ou procedimentos.

4. Caso a informação não esteja no documento,
   diga claramente:
   "Não encontrei essa informação na documentação
   institucional da Escola Aurora."

5. Responda em português.

6. Seja claro, educado e objetivo.
"""

    agent = create_agent(
        model=ChatGoogleGenerativeAI(
            model="gemini-3.1-flash-lite",
            google_api_key=GOOGLE_API_KEY,
        ),
        tools=[busca_documento],
        system_prompt=system_prompt
    )

    return agent