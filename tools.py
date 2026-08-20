from langchain_core.tools import tool


def criar_ferramenta(retriever):

    @tool
    def buscar_documento(pergunta: str) -> str:
        """
        Busca informações no manual institucional da Escola Aurora.
        Use esta ferramenta sempre que precisar responder
        perguntas relacionadas à escola.
        """

        #Faz a busca.
        documentos = retriever.invoke(pergunta)

        if not documentos:
            return "Nenhuma informação relevante foi encontrada."
        #Transforma os documentos encontrados
        #em texto para o agente conseguir utilizá-los.
        resultado = []

        for documento in documentos:

            #Obtém o conteúdo do chunk.
            conteudo = documento.page_content
            #Obtém os metadados, como página e arquivo.
            metadata = documento.metadata

            pagina = metadata.get("page", "desconhecida")

            resultado.append(
                f"[Página {pagina + 1}]\n{conteudo}"
            )
        #Junta os resultados em um único texto.
        return "\n\n---\n\n".join(resultado)
    return buscar_documento