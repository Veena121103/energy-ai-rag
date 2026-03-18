from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load energy data
loader = TextLoader("energy_data.txt")
documents = loader.load()

# Split text into chunks
text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(documents)

# Create embeddings (local)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Store in vector database
db = FAISS.from_documents(docs, embeddings)

# Load Ollama model (phi)
llm = Ollama(model="phi")

# Ask user query
query = input("Ask about energy: ")

# Retrieve relevant documents
retriever = db.as_retriever()
relevant_docs = retriever.invoke(query)

# Combine retrieved content
context = "\n".join([doc.page_content for doc in relevant_docs])

# Create prompt
prompt = f"""
Answer the question based on the context below:

{context}

Question: {query}
"""

# Generate response
response = llm.invoke(prompt)

# Print answer
print("\nAnswer:", response)