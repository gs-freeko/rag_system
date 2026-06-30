# 📦 Installation Guide for RAG System

## System Requirements

### Minimum
- **OS:** Windows, Mac, or Linux
- **Python:** 3.8+
- **RAM:** 4GB (8GB recommended)
- **Disk:** 2GB free (for embeddings model + FAISS index)
- **CPU:** Any modern CPU (no GPU needed!)

### Recommended
- **OS:** Linux or Mac
- **Python:** 3.10+
- **RAM:** 8GB+
- **Disk:** 5GB free
- **Internet:** For downloading models (one-time, ~500MB)

## Installation Steps

### 1. Python Installation

#### Windows
```powershell
# Download from python.org or use:
choco install python

# Verify
python --version
pip --version
```

#### Mac
```bash
# Using Homebrew
brew install python@3.11

# Or download from python.org
# Verify
python3 --version
pip3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Verify
python3 --version
pip3 --version
```

### 2. Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# You should see (venv) at the start of your terminal
```

### 3. Install Python Packages

#### Full Installation (All Features)
```bash
pip install -r requirements.txt
```

**Installs:**
- langchain (RAG framework)
- pypdf (PDF reading)
- faiss-cpu (vector search)
- sentence-transformers (embeddings)
- streamlit (web UI)
- torch (deep learning)
- transformers (ML models)
- huggingface-hub (model downloads)

**Download size:** ~1.5GB
**Time:** 3-5 minutes

#### Minimal Installation (Core Only)
```bash
pip install -r requirements-minimal.txt
```

**Installs only:**
- langchain
- pypdf
- faiss-cpu
- sentence-transformers
- streamlit
- requests

**Download size:** ~500MB
**Time:** 1-2 minutes

### 4. LLM Provider Installation

Choose ONE of these free options:

#### Option A: Groq (No Installation)
```bash
# Just get API key from https://console.groq.com/
export GROQ_API_KEY='your-key'
# That's it!
```

#### Option B: Ollama (Free, Local)

**Windows:**
- Download from https://ollama.ai
- Run the installer
- Opens system tray

**Mac:**
- Download from https://ollama.ai
- Run the .dmg installer

**Linux:**
```bash
curl https://ollama.ai/install.sh | sh

# Then run:
ollama run mistral
```

**Verify installation:**
```bash
ollama --version
```

#### Option C: HuggingFace (Free Tier)
```bash
# No installation needed
# Just get free token from https://huggingface.co/settings/tokens
export HUGGINGFACE_API_KEY='your-token'
```

### 5. Verify Installation

```bash
# Verify Python packages
python -c "import torch; print('PyTorch OK')"
python -c "import faiss; print('FAISS OK')"
python -c "import streamlit; print('Streamlit OK')"

# Verify LLM provider
# For Groq:
echo $GROQ_API_KEY

# For Ollama:
ollama run mistral  # Should start and respond

# For HuggingFace:
echo $HUGGINGFACE_API_KEY
```

## Troubleshooting Installation

### Problem: pip not found
```bash
# Try
python -m pip install -r requirements.txt

# Or upgrade pip
python -m pip install --upgrade pip
```

### Problem: venv not working
```bash
# Install venv package
python -m pip install virtualenv

# Create venv with virtualenv
virtualenv venv
source venv/bin/activate  # Mac/Linux
```

### Problem: SSL Certificate Error
```bash
pip install --trusted-host pypi.org -r requirements.txt
```

### Problem: Out of disk space
- Use `requirements-minimal.txt` instead
- Or free up disk space
- Or use cloud resources

### Problem: Slow download
- Check internet connection
- Try at different time
- Use `--prefer-binary` flag:
```bash
pip install -r requirements.txt --prefer-binary
```

### Problem: Import errors after install
```bash
# Upgrade pip
pip install --upgrade pip

# Reinstall requirements
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

## Post-Installation Setup

### 1. Create data directory
```bash
mkdir -p data
mkdir -p vector_store
```

### 2. Copy your PDF
```bash
cp /path/to/book.pdf data/book.pdf
```

### 3. Create embeddings index
```bash
python main.py --setup
```

**First run will:**
- Download embedding model (~500MB) - ~2 minutes
- Process PDF - ~2 minutes
- Create FAISS index - ~1 minute
- Total: ~5 minutes (one-time)

### 4. Create .env file (Optional but Recommended)
```bash
cp .env.example .env

# Edit .env with your API key
# Windows: notepad .env
# Mac/Linux: nano .env
```

### 5. Test the system
```bash
# CLI test
python main.py --query "What is system design?"

# Or web UI
streamlit run app.py
```

## Verification Checklist

- [ ] Python 3.8+ installed
- [ ] pip working (`pip --version`)
- [ ] Virtual environment created
- [ ] All packages installed (`pip list | grep langchain`)
- [ ] PDF in `data/book.pdf`
- [ ] Vector index created (`vector_store/faiss_index` exists)
- [ ] LLM provider configured (API key or Ollama running)
- [ ] Can run `python main.py --query "test"`
- [ ] Can start `streamlit run app.py`

## Size Reference

| Component | Download | Disk |
|-----------|----------|------|
| Python packages | 500MB-1.5GB | 1-3GB |
| Embedding model | 500MB | 500MB |
| FAISS index (344 pages) | - | 50-100MB |
| **Total** | **~1-2GB** | **~2GB** |

## Network Requirements

- **Initial setup:** ~1GB download (models)
- **After setup:** 
  - Groq: ~10KB per query
  - Ollama: 0KB (local)
  - HuggingFace: ~50KB per query

## Update Packages

Keep packages updated:
```bash
# Check for updates
pip list --outdated

# Update all
pip install -r requirements.txt --upgrade
```

## Uninstall

```bash
# Remove virtual environment
rm -rf venv  # or delete venv folder on Windows

# Or deactivate and remove packages
deactivate
pip uninstall -r requirements.txt -y
```

---

## Additional Resources

- Python: https://www.python.org/
- Virtual Environments: https://docs.python.org/3/tutorial/venv.html
- pip: https://pip.pypa.io/
- Ollama: https://ollama.ai/
- Groq: https://console.groq.com/
- HuggingFace: https://huggingface.co/

**Need help?** Check QUICKSTART.md or README.md
