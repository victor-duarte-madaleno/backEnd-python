from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

def alimentar_base_conhecimento():
    #1.lendo arquivo de regras
    loader = TextLoader("rag_data/employee.txt", encoding="utf-8")
    documentos = loader.load()

    #2. Fatiando o texto em pedaços
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    pedacos = text_splitter.split_documents(documentos)

    #3. Convertendo para matemática e salvando no Chroma
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    
    vectorstore = Chroma.from_documents(
        documents=pedacos, 
        embedding=embeddings, 
        persist_directory="./chroma_db"
    )

if __name__ == "__main__":
    alimentar_base_conhecimento()