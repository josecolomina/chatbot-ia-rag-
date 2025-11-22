# RAG Intelligent Assistant

This project is an **Intelligent Assistant** built upon the **RAG (Retrieval-Augmented Generation)** architecture. It is designed to enable users to interact with private documentation (PDF, TXT, MD) using natural language, providing accurate and context-aware answers by leveraging Large Language Models (LLMs) and vector databases.

The system processes documentation, indexes it semantically, and uses a generative model to synthesize answers based solely on the relevant retrieved information.

## Key Features

*   **Natural Language Queries**: Interact with your documents as if you were talking to an expert.
*   **RAG (Retrieval-Augmented Generation)**: Combines the power of LLMs with the precision of your own knowledge base.
*   **Transparency**: The system cites the sources used to generate each answer.
*   **Data Persistence**: Uses ChromaDB for efficient and persistent vector storage.
*   **Modern Interface**: Clean and functional user interface built with Streamlit.

## System Architecture

The system workflow is divided into two main phases:

1.  **Data Ingestion (Offline)**:
    *   **Loading**: Documents are read from the `data/` directory.
    *   **Splitting**: Texts are divided into manageable chunks to optimize search.
    *   **Embedding**: Chunks are converted into numerical vectors using OpenAI models.
    *   **Storage**: Vectors are saved in ChromaDB for later retrieval.

2.  **Query & Generation (Online)**:
    *   **Retrieval**: Upon a user query, the system searches for the most relevant chunks in the vector database.
    *   **Generation**: The query and the retrieved context are sent to the GPT model, which generates a grounded response.

## Tech Stack

*   **Python**: Main programming language.
*   **LangChain**: Framework for orchestrating the RAG flow and managing components.
*   **OpenAI API**: Provider for language models (`gpt-3.5-turbo`) and embeddings (`text-embedding-3-small`).
*   **ChromaDB**: Open-source vector database for embedding storage.
*   **Streamlit**: Library for building data web apps.

## Setup & Installation

### Prerequisites

*   Python 3.9 or higher.
*   OpenAI API Key.

### Steps

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd rag-assistant
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure environment variables**:
    Rename `.env.example` to `.env` and add your API Key:
    ```env
    OPENAI_API_KEY=sk-your-api-key-here
    ```

## Usage

1.  **Add documents**:
    Place your PDF, TXT, or MD files in the `data/` folder.

2.  **Process documents**:
    Run the ingestion script to create the vector database:
    ```bash
    python ingest.py
    ```

3.  **Start the application**:
    Launch the chat interface:
    ```bash
    streamlit run app.py
    ```
