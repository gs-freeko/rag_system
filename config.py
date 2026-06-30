import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
VECTOR_STORE_DIR = BASE_DIR / "vector_store"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
for dir_path in [DATA_DIR, MODELS_DIR, VECTOR_STORE_DIR, LOGS_DIR]:
    dir_path.mkdir(exist_ok=True)

# File paths
PDF_FILE = DATA_DIR / "book.pdf"
VECTOR_STORE_PATH = VECTOR_STORE_DIR / "faiss_index"
METADATA_PATH = VECTOR_STORE_DIR / "metadata.json"

# Embedding configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # Free, lightweight, 384 dimensions
EMBEDDING_DIMENSION = 384

# Chunking configuration
CHUNK_SIZE = 1000  # Characters per chunk
CHUNK_OVERLAP = 200  # Overlap between chunks

# LLM Configuration - Using FREE APIs
# Option 1: Groq API (Very fast, free tier: 30 requests per minute)
GROQ_API_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.1-8b-instant"  # Free model on Groq

# Option 2: Ollama Local (Completely offline, no API key needed)
# Install from: https://ollama.ai
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "mistral"  # or "llama2", "neural-chat", "openchat"

# Option 3: HuggingFace Inference API (Free tier available)
HUGGINGFACE_MODEL = "google/flan-t5-base"
HUGGINGFACE_ENDPOINT = "https://api-inference.huggingface.co/models/{model}"

# Select which LLM to use (1, 2, or 3)
LLM_PROVIDER = "groq"  # Options: "groq", "ollama", "huggingface"

# RAG parameters
SEARCH_K = 5  # Number of chunks to retrieve
TEMPERATURE = 0.7
MAX_TOKENS = 1000

# Logging
LOG_LEVEL = "INFO"
