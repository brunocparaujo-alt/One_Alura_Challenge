from config import PDF_PATH
from pdf_loader import carregar_pdf, criar_chunks, criar_vector_store, perguntar_agente
from embeding import criar_embeddings
from retriver import criar_retriever
from tools import criar_ferramenta
from agente import criar_agente


def main():
    documentos = carregar_pdf(PDF_PATH)
    print(f"PDF carregado: {len(documentos)} páginas.")

    chunks = criar_chunks(documentos)

    print(f"Quantidade de chunks criada: {len(chunks)}")

    embeddings = criar_embeddings()
    print("Embeddings configurados.")

    vector_store = criar_vector_store(chunks, embeddings)
    print("Vector store criado.")

    retriever = criar_retriever(vector_store)
    print("Retriever criado.")

    buscar_documento = criar_ferramenta(retriever)
    print("Ferramenta de busca criada.")

    agent = criar_agente(buscar_documento)
    print("Agente da Escola Aurora pronto!")

    while True:
        pergunta = input(
            "\nFaça uma pergunta para a Escola Aurora "
            "(ou digite 'sair'): "
        )
        if pergunta.lower() == "sair":
            print("Encerrando o assistente.")
            break
        resposta = perguntar_agente(agent, pergunta)
        
        print("\nAssistente Aurora:")
        print(resposta)

if __name__ == "__main__":
    main()