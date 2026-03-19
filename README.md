# Energy AI Assistant using RAG (LangChain + Ollama)

## 🚀 Project Overview
This project is an AI-powered assistant that answers energy-related questions using Retrieval-Augmented Generation (RAG).

It combines:
- LangChain for orchestration
- FAISS for vector storage
- Ollama (phi model) as a local LLM
- HuggingFace embeddings for semantic search

## ⚡ Features
- Answers questions about renewable energy
- Uses local LLM (no API key required)
- Efficient retrieval using vector database
- Works offline (after setup)

## 🛠 Tech Stack
- Python
- LangChain
- Ollama (phi)
- FAISS
- HuggingFace Embeddings

## ▶️ How to Run

##1. Clone the repository
git clone https://github.com/your-username/energy-ai-rag.git
cd energy-ai-rag


### 2. Install dependencies
python -m pip install langchain langchain-community langchain-text-splitters sentence-transformers faiss-cpu


### 3. Install Ollama and pull model
ollama pull phi


### 4. Run the project
python main.py


## 💡 Example

Input:
What is solar energy?


Output:
Solar energy is a renewable energy source that converts sunlight into electricity using solar panels...


## 🎯 Use Case
This system demonstrates how AI can be applied to energy systems for:
- Knowledge retrieval
- Decision support
- Sustainable energy insights

## 🔮 Future Improvements
- Add real-time energy datasets
- Build web interface (Streamlit)
- Integrate multiple documents for richer context
- Expand to smart grid analytics

## 👩‍💻 Author
Veena Himalaya Nelapudi

## 📸 Demo Screenshot

![Demo Screenshot](https://raw.githubusercontent.com/Veena121103/energy-ai-rag/main/screenshot.png)


