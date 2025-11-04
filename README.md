Asistente de Soporte Técnico Interno con RAG y LLMs Locales

1. Planteamiento del Problema
1.a. Negocio y Objetivos
•	Negocio: El proyecto se sitúa en una empresa de software de tamaño mediano (SaaS) que experimenta un crecimiento rápido. El equipo de soporte técnico (nivel 1) invierte una cantidad desproporcionada de tiempo (estimada en un 30% de su jornada) buscando manualmente información para resolver tickets de clientes.
•	Problema: La base de conocimiento de la empresa está fragmentada. La información reside en múltiples silos: manuales de producto en formato PDF, guías técnicas en archivos .txt, etc. Esta dispersión provoca retrasos en la resolución y respuestas inconsistentes a los clientes.
•	Objetivos del Proyecto:
o	Reducir el Tiempo Medio de Resolución (TMR) de tickets en un 20% mediante la centralización del acceso a la información.
o	Mejorar la precisión de las respuestas del Nivel 1, asegurando que se basen en la documentación oficial.
o	Desarrollar un prototipo funcional (MVP) de un asistente de IA que utilice un LLM para responder preguntas en lenguaje natural, basándose exclusivamente en la base de conocimiento interna.
1.b. Hipótesis
La implementación de un sistema de Generación Aumentada por Recuperación (RAG), que combine un Modelo de Lenguaje Grande (LLM) local con una base de datos vectorial de la documentación interna, permitirá a los agentes de soporte obtener respuestas precisas y contextualizadas de forma instantánea.
Se postula que este sistema será más rápido que la búsqueda manual y evitará el riesgo de "alucinaciones" (invención de información) de los LLMs tradicionales, al forzar al modelo a basar sus respuestas únicamente en el contexto recuperado.
1.c. Qué acciones se realizarán con los entregables
El entregable principal es un prototipo funcional del asistente (la aplicación app.py desarrollada con Streamlit).
1.	Evaluación Técnica (Pruebas de Unidad): El prototipo se someterá a un plan de pruebas estructurado (ver Anexos) para medir su precisión (Pruebas P), robustez (Pruebas R) y manejo de ambigüedad (Pruebas A).
2.	Prueba Piloto (UAT): El prototipo se entregará a un grupo de 3-5 agentes de soporte para que lo utilicen en paralelo a sus métodos actuales durante una semana.
3.	Análisis de Viabilidad: Se recopilará feedback cualitativo (facilidad de uso) y cuantitativo (tiempo ahorrado) del piloto. Con base en estos resultados, la gerencia de TI decidirá si el proyecto es viable para una implementación a escala, invirtiendo en la ingesta completa de datos y un despliegue robusto.


2. Acceso a Datos
2.a. Tipo de Datos
Los datos utilizados para el prototipo son una simulación de la base de conocimiento interna de la empresa, compuestos por datos no estructurados y estructurados.
2.b. Estructurados
Aunque el prototipo se centró en datos no estructurados, la arquitectura está diseñada para incorporar fácilmente datos estructurados. La siguiente fase del proyecto incluiría:
•	Historial de Tickets: Una exportación .csv del sistema de tickets (ej. Jira, Zendesk) con columnas como problema, solucion_aplicada, producto.
•	Catálogo de Productos: Una tabla SQL o JSON con las versiones y especificaciones de los productos.
2.c. No estructurados
Esta fue la base del prototipo. Se utilizó un conjunto de documentos que simulan el entorno real:
•	Manuales de Producto (.pdf): Documentación técnica densa (ej. manual_producto_gamma.pdf).
•	Guías de Soporte (.txt): Archivos de texto plano con soluciones paso a paso (ej. guia_error_401.txt).
•	Preguntas Frecuentes (.txt): Listas de preguntas y respuestas comunes (ej. faq_soporte_N1.txt).
•	Documentación Irrelevante (.txt): Archivos utilizados para probar la robustez del sistema y su capacidad de rechazar preguntas fuera de alcance (ej. politicas_cafeteria.txt).


3. Tipo de Solución a Elaborar
Se desarrolló una solución de Generación Aumentada por Recuperación (RAG) ejecutada 100% de forma local, garantizando la privacidad de los datos y eliminando costos de API.
La arquitectura tecnológica seleccionada fue:
1.	Orquestación (Framework): LangChain. Se utilizó para construir y conectar toda la cadena de procesamiento de datos y consultas.
2.	Modelos de Embeddings (Codificación): Hugging Face (all-MiniLM-L6-v2). Se eligió este modelo por su alto rendimiento y eficiencia para ejecutarse en CPU, convirtiendo los documentos de texto en vectores numéricos.
3.	Base de Datos Vectorial (Almacenamiento): ChromaDB. Se seleccionó por ser una base de datos vectorial local, gratuita y de fácil integración con LangChain.
4.	Modelo de Lenguaje (Generación): Ollama (con llama3 y gemma3:4b). Se optó por Ollama para ejecutar LLMs de código abierto localmente. Esto es crucial para el objetivo de negocio, ya que asegura que los datos sensibles de la empresa (manuales, tickets) nunca salgan de la red interna.
5.	Frontend (Interfaz): Streamlit. Se utilizó para crear rápidamente una interfaz de chat interactiva para el prototipo.
El componente más crítico de la solución fue la Ingeniería de Prompts. Las pruebas iniciales (Pruebas R-01 y A-01) revelaron que un prompt genérico fallaba al (a) responder preguntas no técnicas y (b) manejar preguntas vagas. La solución fue implementar un "prompt blindado" con reglas estrictas que obligan al LLM a rechazar consultas fuera de alcance y a pedir clarificación, mejorando drásticamente la fiabilidad del asistente.

4. Cronograma de trabajo
El desarrollo del prototipo se completó en un cronograma de 8 semanas, incluyendo las fases de depuración y refinamiento.

Semana	Hito Clave	Tareas Específicas
Semana 1-2	1. Definición y Recolección	* Definir el alcance del MVP (Soporte Nivel 1). 
* Entrevistas con agentes de soporte. 
* Recolección y creación de los documentos de prueba (PDFs, TXTs).
Semana 3	2. Pipeline de Datos (Ingesta)	* Desarrollo del script cargar_datos.py. 
* Implementación de PyPDFLoader y TextLoader. 
* Configuración de la base de datos ChromaDB.
Semana 4	3. Desarrollo del Backend RAG	* Desarrollo del script chatbot.py. 
* Integración de Ollama y el modelo de embeddings. 
* Creación del prompt inicial (v1).
Semana 5	4. Desarrollo del Frontend	* Creación de la interfaz de usuario (app.py) con Streamlit. 
* Conexión del frontend con el backend RAG.
Semana 6	5. Depuración y Pruebas Técnicas	* Resolución de conflictos de entorno y dependencias (ModuleNotFoundError). 
* Corrección de errores de la base de datos (sqlite3.OperationalError). 
* Ejecución del plan de pruebas P (Precisión).
Semana 7	6. Refinamiento y Pruebas de Lógica	* Ejecución de pruebas R (Robustez) y A (Ambigüedad). 
* Iteración y refinamiento (Ingeniería de Prompts) para corregir los fallos de las pruebas R-01 y A-01.
Semana 8	7. Documentación y Entrega	* Preparación del informe final del proyecto. 
* Grabación de una demo del prototipo funcional. 
* Presentación de resultados.

