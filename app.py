import streamlit as st
from chatbot import crear_cadena_rag

# 1. Configuración de la página
st.set_page_config(page_title="Asistente de Soporte", layout="wide")
st.title("🤖 Asistente de Soporte Técnico Interno")
st.caption("Impulsado por LLMs y la base de conocimiento interna.")

# 2. Cargar la cadena RAG
@st.cache_resource
def cargar_cadena():
    return crear_cadena_rag()

rag_chain = cargar_cadena()

# 3. Inicializar el historial del chat
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "¿En qué puedo ayudarte hoy?"}]

# 4. Mostrar mensajes del historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Lógica de entrada del usuario
if prompt := st.chat_input("Escribe tu consulta aquí..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generar respuesta del asistente
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            # 5.a. Invocar la cadena RAG
            response = rag_chain.invoke({"input": prompt})
            respuesta = response["answer"]
            
            # 5.b. Extraer fuentes
            fuentes = []
            if "context" in response:
                for doc in response["context"]:
                    source = doc.metadata.get('source', 'N/A')
                    page = doc.metadata.get('page', 'N/A')
                    fuentes.append(f"{source} (Pág. {page})")
            
            if fuentes:
                respuesta_con_fuentes = f"{respuesta}\n\n---\n**Fuentes:**\n* " + "\n* ".join(list(set(fuentes)))
            else:
                respuesta_con_fuentes = respuesta

            st.markdown(respuesta_con_fuentes)
            
    # Añadir respuesta del asistente al historial
    st.session_state.messages.append({"role": "assistant", "content": respuesta_con_fuentes})