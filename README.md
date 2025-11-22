# Asistente Inteligente RAG

Este proyecto consiste en un **Asistente Inteligente** basado en la arquitectura **RAG (Retrieval-Augmented Generation)**. Su objetivo es permitir a los usuarios interactuar con documentos privados (PDF, TXT, MD) mediante lenguaje natural, obteniendo respuestas precisas y contextualizadas gracias al uso de Modelos de Lenguaje (LLMs) y bases de datos vectoriales.

El sistema procesa la documentación, la indexa semánticamente y utiliza un modelo generativo para sintetizar respuestas basadas únicamente en la información relevante recuperada.

## Características Principales

*   **Consultas en Lenguaje Natural**: Interactúa con tus documentos como si hablaras con un experto.
*   **RAG (Retrieval-Augmented Generation)**: Combina la potencia de los LLMs con la precisión de tu propia base de conocimientos.
*   **Transparencia**: El sistema cita las fuentes utilizadas para generar cada respuesta.
*   **Persistencia de Datos**: Uso de ChromaDB para almacenar los vectores de forma eficiente y persistente.
*   **Interfaz Moderna**: Interfaz de usuario limpia y funcional construida con Streamlit.

## Arquitectura del Sistema

El flujo de trabajo del sistema se divide en dos fases principales:

1.  **Ingesta de Datos (Offline)**:
    *   **Carga**: Se leen los documentos desde el directorio `data/`.
    *   **Fragmentación (Splitting)**: Los textos se dividen en fragmentos manejables (chunks) para optimizar la búsqueda.
    *   **Vectorización (Embedding)**: Se convierten los fragmentos en vectores numéricos utilizando modelos de OpenAI.
    *   **Almacenamiento**: Los vectores se guardan en ChromaDB para su recuperación posterior.

2.  **Consulta y Generación (Online)**:
    *   **Recuperación**: Ante una pregunta del usuario, el sistema busca los fragmentos más relevantes en la base de datos vectorial.
    *   **Generación**: Se envía la pregunta junto con el contexto recuperado al modelo GPT, que genera una respuesta fundamentada.

## Tecnologías Utilizadas

*   **Python**: Lenguaje principal del proyecto.
*   **LangChain**: Framework para la orquestación del flujo RAG y la gestión de componentes.
*   **OpenAI API**: Proveedor de los modelos de lenguaje (`gpt-3.5-turbo`) y embeddings (`text-embedding-3-small`).
*   **ChromaDB**: Base de datos vectorial de código abierto para el almacenamiento de embeddings.
*   **Streamlit**: Biblioteca para la creación rápida de aplicaciones web de datos.

## Configuración e Instalación

### Prerrequisitos

*   Python 3.9 o superior.
*   Una clave de API de OpenAI.

### Pasos

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repositorio>
    cd rag-assistant
    ```

2.  **Crear un entorno virtual**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurar variables de entorno**:
    Renombra el archivo `.env.example` a `.env` y añade tu API Key:
    ```env
    OPENAI_API_KEY=sk-tu-clave-api-aqui
    ```

## Uso

1.  **Añadir documentos**:
    Coloca tus archivos PDF, TXT o MD en la carpeta `data/`.

2.  **Procesar documentos**:
    Ejecuta el script de ingesta para crear la base de datos vectorial:
    ```bash
    python ingest.py
    ```

3.  **Iniciar la aplicación**:
    Lanza la interfaz de chat:
    ```bash
    streamlit run app.py
    ```

## Estructura del Proyecto

```
rag-assistant/
├── app.py           # Aplicación principal (Streamlit)
├── ingest.py        # Script de procesamiento de documentos
├── rag_core.py      # Lógica del núcleo RAG
├── data/            # Directorio para documentos fuente
├── chroma_db/       # Almacenamiento persistente de vectores
├── .env             # Variables de entorno (API Keys)
└── requirements.txt # Dependencias del proyecto
```
