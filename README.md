1. cargar_datos.py
--------------------
Este script prepara todo el conocimiento. Es el "trabajo sucio" que se hace antes de que el bot pueda responder.

Qué hace (Paso a paso):

Lee los Documentos: Busca en tu carpeta documentos/ y carga todos los archivos (.pdf, .txt, etc.) en la memoria.

Los "Trocea": Un manual de 50 páginas es demasiado para la IA. Este script lo "corta" en pedazos más pequeños (chunks) de unos 1000 caracteres cada uno.

Los "Traduce" (Embeddings): Usa el modelo de Hugging Face (all-MiniLM-L6-v2) para convertir esos pedazos de texto en vectores (listas de números). Esto es como crear un índice súper avanzado donde los temas similares tienen números similares.

Almacena: Guarda todos estos vectores numéricos en la base de datos ChromaDB (la carpeta chroma_db).

¿Cuándo se usa? Lo ejecutas solo una vez al inicio, o cada vez que quieras actualizar la memoria del bot con nuevos documentos. No se usa mientras chateas.



2. chatbot.py
----------------
Este script define cómo se debe responder a una pregunta. No tiene interfaz gráfica, es pura lógica.

Qué hace (Paso a paso):

Define el Prompt: Aquí es donde escribimos las reglas estrictas (el PROMPT_TEMPLATE). Le decimos a la IA: "Eres un asistente de soporte", "No respondas sobre la cafetería", "Pide más detalles si la pregunta es vaga", etc.

Carga las Herramientas: Carga la base de datos ChromaDB (que creamos antes) y se conecta al LLM (a Ollama).

Crea la Cadena RAG: Usando LangChain, define la "receta" (la cadena rag_chain):

Paso A (Recuperar): "Cuando te llegue una pregunta, primero busca en ChromaDB los 3 pedazos de texto más relevantes."

Paso B (Generar): "Toma esos pedazos (el contexto), ponlos en el Prompt junto a la pregunta, y envíaselo todo a Ollama para que genere la respuesta."

¿Cuándo se usa? Nunca lo ejecutas directamente. El archivo app.py lo importa para poder usar su función principal (crear_cadena_rag()).



3. app.py
---------------
Este script es la cara visible del proyecto. Es la interfaz gráfica con la que interactúa el usuario.

Qué hace (Paso a paso):

Dibuja la Pantalla: Usa Streamlit para crear la página web (el título, la barra de chat, el historial de la conversación).

Maneja la Conversación: Guarda en la memoria de la sesión (st.session_state) lo que tú escribes y lo que el bot responde, para que el chat no se borre.

Activa el Cerebro: Cuando tú escribes una pregunta y presionas "Enter":

Muestra tu pregunta en pantalla.

Le pasa tu pregunta a la "cadena RAG" (que importó desde chatbot.py).

Espera a que chatbot.py haga todo su trabajo (buscar en Chroma y hablar con Ollama).

Recibe la respuesta final.

Muestra la Respuesta: Escribe la respuesta del bot en la pantalla.

¿Cuándo se usa? Es el script que ejecutas para iniciar todo el programa (python -m streamlit run app.py). Es tu aplicación final.


----------------------

Resumen de la Conexión:
cargar_datos.py ➔ Crea la Base de Datos (chroma_db)


...luego...


chatbot.py ➔ Lee chroma_db y habla con Ollama


...y...


app.py ➔ Llama a chatbot.py y le muestra la respuesta al Usuario