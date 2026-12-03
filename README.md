# Local RAG Chatbot with Streamlit and Ollama

A local Retrieval-Augmented Generation (RAG) chatbot application built using **Streamlit**, **LangChain**, **FAISS**, and **Ollama (`gemma2:2b`)**. This application allows users to query a custom knowledge base (`cppData.txt`) using embeddings for context-aware responses[cite: 1, 2, 3].

## Key Features
* **Local LLM Integration:** Powered by Ollama running the `gemma2:2b` model via LangChain[cite: 1].
* **Vector Search & RAG:** Uses HuggingFace embeddings (`all-MiniLM-L6-v2`) and FAISS vector database to retrieve relevant context from technical documentation[cite: 2, 3].
* **Interactive UI:** Built with Streamlit for a clean web interface, complete with various component references[cite: 1, 5].

## Project Structure
* `app.py`: Main Streamlit web application running the chatbot chain[cite: 1].
* `cppData.txt`: Knowledge base containing C++ programming questions, definitions, and concepts[cite: 2].
* `streamlitControlls.py`: Reference script demonstrating various Streamlit UI widgets and inputs[cite: 5].
* `requirements.txt`: Project dependencies configuration[cite: 4].

## Prerequisites & Installation

1. Make sure you have **Python** and **Ollama** installed locally with the `gemma2:2b` model pulled:
   bash
   ollama pull gemma2:2b

2. Install the required Python packages:
pip install -r requirements.txt
[cite: 4]

3. How to Run
Launch the Streamlit app by running:
streamlit run app.py
[cite: 1, 4, 5]
