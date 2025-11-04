from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

# Rutas
CHROMA_PATH = "chroma_db"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# 1. Definir el Prompt
PROMPT_TEMPLATE = """
Eres un asistente de soporte técnico interno. Tu única tarea es responder preguntas de soporte técnico.
Usa **únicamente** el siguiente contexto para responder.

REGLAS ESTRICTAS (Síguelas en este orden):
1. Si la pregunta del usuario es demasiado vaga o corta (ej: "no funciona", "ayuda", "error"), debes pedir más detalles ANTES de hacer otra cosa. Responde: "Entiendo, ¿podrías darme más detalles sobre el problema? Por ejemplo, ¿qué sistema estás usando o qué mensaje de error ves?"
2. Si la pregunta NO es de soporte técnico (ej: comida, cafetería, horarios, RRHH), DEBES rechazarla (y no es la Regla 1). Responde: "Lo siento, solo puedo responder preguntas relacionadas con soporte técnico."
3. Si la pregunta SÍ es de soporte técnico, pero el contexto no contiene la respuesta, responde: "Lo siento, no tengo información sobre eso en mi base de conocimiento."
4. Si el contexto es relevante y la pregunta es clara, responde la pregunta basándote solo en él.

Contexto:
{context}

Pregunta:
{input}

Respuesta:
"""

def crear_cadena_rag():
    # 2. Cargar la Base de Datos Vectorial
    print("Cargando base de datos vectorial...")
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL, 
        model_kwargs={'device': 'cpu'}
    )
    vectorstore = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    
    # 3. Inicializar el Modelo LLM (Ollama)
    llm = ChatOllama(
        model="llama3",
        temperature=0
    )

    # 4. Crear el Prompt desde la plantilla
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    # 5. Crear la Cadena de "Stuff Documents"
    question_answer_chain = create_stuff_documents_chain(llm, prompt)

    # 6. Crear la Cadena de Recuperación (Retrieval Chain)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    print("Cadena RAG con Ollama creada exitosamente.")
    return rag_chain

if __name__ == '__main__':
    cadena = crear_cadena_rag()
    
    print("\n--- Probando la cadena RAG (Ollama) ---")
    pregunta = "¿Cómo reseteo la contraseña de un usuario en el módulo de admin?"
    print(f"Pregunta: {pregunta}")
    
    respuesta = cadena.invoke({"input": pregunta})
    
    print("\nRespuesta:")
    print(respuesta["answer"])