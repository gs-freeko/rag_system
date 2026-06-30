# 🏗️ System Design RAG System

A **Retrieval-Augmented Generation (RAG)** system for the ByteByteGo System Design Guide using **100% free APIs and open-source tools**.

## 🌟 Features

- ✅ **Free & Open Source** - No paid APIs required
- ✅ **Multiple LLM Options** - Groq, Ollama (local), HuggingFace
- ✅ **Fast Semantic Search** - FAISS vector database
- ✅ **Web UI** - Beautiful Streamlit interface
- ✅ **CLI** - Command-line interface for automation
- ✅ **Interactive Chat** - Real-time conversation mode
- ✅ **Context Retrieval** - See source references for answers
- ✅ **No GPU Required** - Runs on CPU (embeddings are lightweight)

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies

```bash
# Clone or download the project
cd rag_system

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 2. Prepare PDF

```bash
mkdir -p data
# Copy your PDF file
cp /path/to/your/book.pdf data/book.pdf
```

### 3. Create Vector Index

This processes the PDF and creates embeddings:

```bash
python main.py --setup
```

**Expected output:**
```
Loading PDF from data/book.pdf
Loaded 344 pages from PDF
Chunking 344 documents
Created 2847 chunks
Creating embeddings for 2847 texts
Generated embeddings with shape: (2847, 384)
FAISS index created with 2847 vectors
Metadata saved to vector_store/metadata.json

Vector Store Created Successfully!
Total vectors: 2847
Embedding dimension: 384
Model: Sentence-Transformers (all-MiniLM-L6-v2)
```

### 4. Choose & Setup LLM Provider

Pick **ONE** of these free options:

#### Option A: Groq (⭐ Recommended - Fastest)

```bash
# 1. Visit: https://console.groq.com/
# 2. Sign up (free, no credit card needed)
# 3. Get API key from dashboard
# 4. Set environment variable:

export GROQ_API_KEY='your-api-key-here'

# 5. In config.py, set:
LLM_PROVIDER = "groq"
```

**Groq Advantages:**
- ✅ No credit card required
- ✅ Free tier: 30 requests/minute
- ✅ Very fast inference (thousands of tokens/sec)
- ✅ Supports state-of-the-art models (Mixtral, Llama)
- ✅ No monthly limits

#### Option B: Ollama (🔓 Completely Local & Free)

```bash
# 1. Install Ollama: https://ollama.ai

# 2. Start a model (in new terminal):
ollama run mistral
# Or: ollama run llama2
# Or: ollama run neural-chat

# 3. In config.py, set:
LLM_PROVIDER = "ollama"
OLLAMA_MODEL = "mistral"

# That's it! No API key needed, runs completely offline
```

**Ollama Advantages:**
- ✅ Completely free & open source
- ✅ Runs 100% locally (no internet needed)
- ✅ No rate limits
- ✅ Privacy (data never leaves your machine)
- ✅ CPU support (no GPU needed)

#### Option C: HuggingFace (📊 Free Tier)

```bash
# 1. Visit: https://huggingface.co/settings/tokens
# 2. Create a free account
# 3. Generate access token
# 4. Set environment variable:

export HUGGINGFACE_API_KEY='your-token-here'

# 5. In config.py, set:
LLM_PROVIDER = "huggingface"
```

**HuggingFace Notes:**
- Free tier has limited requests
- Inference API rate limits apply
- Good for testing

### 5. Run the Application

#### A. Web Interface (Recommended)

```bash
streamlit run app.py
```

Then open: http://localhost:8501

#### B. Command Line

```bash
# Single query with context
python main.py --query "What is microservices architecture?" --context

# Interactive chat
python main.py --chat

# Check statistics
python main.py --stats
```

#### C. Python API

```python
from vector_store import VectorStore
from rag_engine import RAGEngine

# Load vector store
vector_store = VectorStore()
vector_store.load_index("vector_store/faiss_index", "vector_store/metadata.json")

# Create RAG engine
rag = RAGEngine(vector_store)

# Query
result = rag.query("What is system design?")
print(result["answer"])
```

## 📋 Complete Installation Checklist

- [ ] Python 3.8+ installed
- [ ] pip installed
- [ ] Virtual environment created
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] PDF copied to `data/book.pdf`
- [ ] Vector index created: `python main.py --setup`
- [ ] LLM provider configured (Groq/Ollama/HuggingFace)
- [ ] Environment variable set (if using Groq or HuggingFace)
- [ ] Test run successful

## 🎯 Usage Examples

### Via CLI

```bash
# Setup
python main.py --setup

# Query with context
python main.py --query "Explain Docker" --context

# Chat mode
python main.py --chat

# Statistics
python main.py --stats

# Using custom PDF
python main.py --setup --pdf /path/to/custom.pdf

# Force recreate index
python main.py --setup --force
```

### Via Web UI

```bash
streamlit run app.py
```

- Open http://localhost:8501
- Type your question
- Adjust context chunks (1-10)
- View retrieved documents
- See similarity scores

### Via Python

```python
from pdf_processor import PDFProcessor
from vector_store import VectorStore, setup_vector_store
from rag_engine import RAGEngine

# 1. Process PDF
processor = PDFProcessor()
chunks, texts = processor.process_pdf("data/book.pdf")

# 2. Create vector store
vector_store = setup_vector_store(texts)

# 3. Create RAG engine
rag = RAGEngine(vector_store)

# 4. Query
result = rag.query("Your question here")
print(result["answer"])
print("\nContext:")
for ctx in result["context"]:
    print(f"- {ctx[:100]}...")
```

## 🏗️ Project Structure

```
rag_system/
├── config.py              # Configuration (adjust settings here)
├── pdf_processor.py       # PDF extraction and chunking
├── vector_store.py        # FAISS vector database management
├── rag_engine.py          # RAG pipeline with LLM integration
├── main.py                # CLI interface
├── app.py                 # Streamlit web interface
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── data/                  # Your PDF files
│   └── book.pdf
├── vector_store/          # Generated FAISS index
│   ├── faiss_index        # FAISS binary index
│   └── metadata.json      # Chunk metadata
└── README.md              # This file
```

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Chunking
CHUNK_SIZE = 1000         # Characters per chunk (↑ for longer context)
CHUNK_OVERLAP = 200       # Overlap between chunks

# LLM
LLM_PROVIDER = "groq"     # groq, ollama, or huggingface
TEMPERATURE = 0.7         # 0=deterministic, 1=creative
MAX_TOKENS = 1000         # Max response length

# Retrieval
SEARCH_K = 5              # Number of chunks to retrieve
```

## 🆘 Troubleshooting

### Problem: "Vector store not found"
```bash
python main.py --setup
```
Make sure PDF is at `data/book.pdf`

### Problem: "GROQ_API_KEY not set"
```bash
export GROQ_API_KEY='your-actual-key'
echo $GROQ_API_KEY  # Verify it's set
```

### Problem: "Ollama is not running"
```bash
# Start Ollama in a new terminal
ollama run mistral
```

### Problem: "ModuleNotFoundError"
```bash
pip install -r requirements.txt --upgrade
```

### Problem: Slow performance
- **For faster retrieval:** Reduce `CHUNK_SIZE` in config.py
- **For faster LLM:** Use Groq (fastest free option)
- **For offline use:** Use Ollama (no latency from API)

## 📊 Performance Notes

- **Indexing:** ~2-3 minutes for 344-page PDF (one-time)
- **Retrieval:** <100ms for vector search
- **Generation:** 
  - Groq: 1-5 seconds (very fast)
  - Ollama: 5-30 seconds (depends on model & hardware)
  - HuggingFace: 5-15 seconds

- **Memory:** ~500MB for indices + embeddings model

## 🔐 Privacy & Cost

### Privacy
- ✅ Groq: Connections are HTTPS encrypted
- ✅ Ollama: 100% local, zero data sent anywhere
- ⚠️ HuggingFace: Your queries sent to HuggingFace servers

### Cost
- ✅ Groq: FREE (no credit card required, limits: 30 req/min)
- ✅ Ollama: FREE (open source)
- ⚠️ HuggingFace: FREE tier with limits, paid plans available

## 📚 Learning Resources

### About RAG
- [LangChain Documentation](https://python.langchain.com/)
- [What is RAG?](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)
- [FAISS Guide](https://faiss.ai/)

### Free LLM Resources
- [Groq Console](https://console.groq.com/)
- [Ollama Models](https://ollama.ai/library)
- [HuggingFace Spaces](https://huggingface.co/spaces)

### System Design Reference
- [ByteByteGo YouTube](https://www.youtube.com/c/ByteByteGo)
- [System Design Primer](https://github.com/donnemartin/system-design-primer)

## 🤝 Contributing

Feel free to:
- Report issues
- Suggest improvements
- Add new LLM providers
- Optimize performance

## 📄 License

Open source - use freely

## 🎓 Educational Use

This system is perfect for:
- 📖 Learning system design concepts
- 💼 Interview preparation
- 🔍 Research and documentation
- 👨‍🏫 Educational demonstrations

## ⭐ Pro Tips

1. **First time?** → Use **Ollama** (no API key hassle)
2. **Want speed?** → Use **Groq** (fastest inference)
3. **Privacy critical?** → Use **Ollama** (local only)
4. **Quick test?** → Use **HuggingFace** free tier
5. **Customize chunks?** → Edit `CHUNK_SIZE` in `config.py`
6. **Add custom PDF?** → Copy to `data/` folder, run setup
7. **Save for later?** → Vector store persists automatically
8. **Multiple PDFs?** → Merge into one or reindex

## 🚨 Important Notes

- The embedding model is **~500MB** and downloads on first use
- FAISS index size depends on PDF (e.g., 344 pages ≈ 50-100MB)
- No GPU needed (CPU works fine)
- All operations can run offline (with Ollama)

---

**Happy learning! 🎉**

For questions or support, check the troubleshooting section or refer to the documentation links above.
