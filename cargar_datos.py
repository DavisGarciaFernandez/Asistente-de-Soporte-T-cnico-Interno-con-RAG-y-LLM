import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# 1. Definir la ruta a los documentos
DATA_PATH = "documentos/"
# 2. Definir la ruta de la base de datos vectorial
CHROMA_PATH = "chroma_db"
# 3. Definir el modelo de embeddings local (gratuito)
EMBEDDING_MODEL = "all-MiniLM-L6-v2" 

def cargar_y_procesar_documentos():
    print("Iniciando carga de documentos...")
    
    # 1. Cargar PDFs
    print("Cargando archivos PDF...")
    pdf_loader = DirectoryLoader(
        DATA_PATH, 
        glob="**/*.pdf", 
        loader_cls=PyPDFLoader, 
        show_progress=True
    )
    documentos_pdf = pdf_loader.load()
    print(f"Se cargaron {len(documentos_pdf)} páginas PDF.")

    # 2. Cargar TXTs
    print("Cargando archivos TXT...")
    txt_loader = DirectoryLoader(
        DATA_PATH, 
        glob="**/*.txt", 
        loader_cls=TextLoader, 
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True
    )
    documentos_txt = txt_loader.load()
    print(f"Se cargaron {len(documentos_txt)} archivos TXT.")

    # 3. Combinar las listas de documentos
    documentos = documentos_pdf + documentos_txt
    
    if not documentos:
        print("No se encontraron documentos. Asegúrate de ponerlos en la carpeta 'documentos'")
        return
        
    print(f"Total de documentos cargados (PDFs + TXTs): {len(documentos)}")

    print("Dividiendo documentos en fragmentos...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(documentos)
    print(f"Documentos divididos en {len(splits)} fragmentos.")

    print(f"Creando embeddings locales con '{EMBEDDING_MODEL}' (esto puede tardar)...")
    
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cpu'}
    )
    
    # Creamos la base de datos vectorial y la guardamos en disco
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory=CHROMA_PATH
    )
    
    print(f"¡Base de datos vectorial creada y guardada en '{CHROMA_PATH}'!")

if __name__ == "__main__":
    print("Asegúrate de borrar la carpeta 'chroma_db' antes de ejecutar.")
    cargar_y_procesar_documentos()