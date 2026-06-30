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
