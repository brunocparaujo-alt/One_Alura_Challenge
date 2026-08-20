def criar_retriever(vector_store):
    """
    Transforma o vector store em um retriever,
    que será utilizado para procurar informações
    relacionadas à pergunta do usuário.
    """
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )
    return retriever