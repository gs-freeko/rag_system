# 🆘 Troubleshooting Guide

## Installation Issues

### "pip: command not found"

**Problem:** pip is not in your PATH

**Solutions:**
```bash
# Try python -m pip instead
python -m pip install -r requirements.txt

# Or use pip3
pip3 install -r requirements.txt

# Check Python installation
python --version

# Reinstall Python from python.org
```

### "ModuleNotFoundError: No module named 'langchain'"

**Problem:** Packages not installed

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Reinstall
pip install -r requirements.txt --force-reinstall
```

### "No space left on device"

**Problem:** Disk is full

**Solutions:**
```bash
# Check disk space
df -h

# Use minimal requirements
pip install -r requirements-minimal.txt

# Or clean pip cache
pip cache purge
```

### "SSL: CERTIFICATE_VERIFY_FAILED"

**Problem:** SSL certificate issue

**Solutions:**
```bash
# Bypass SSL temporarily
pip install -r requirements.txt --trusted-host pypi.org --trusted-host files.pythonhosted.org

# Or install certifi
pip install certifi

# On Mac, run:
/Applications/Python\ 3.x/Install\ Certificates.command
```

## Setup Issues

### "PDF file not found: data/book.pdf"

**Problem:** PDF is not in correct location

**Solution:**
```bash
# Check directory structure
ls -la data/  # Mac/Linux
# or
dir data  # Windows

# Copy PDF to correct location
mkdir -p data
cp /path/to/your-book.pdf data/book.pdf

# Verify
python -c "from pathlib import Path; print(Path('data/book.pdf').exists())"
```

### "FAISS index creation fails"

**Problem:** Not enough memory or corrupted file

**Solutions:**
```bash
# Force recreate
python main.py --setup --force

# Or reduce chunk size in config.py
CHUNK_SIZE = 500  # Smaller chunks = faster

# Check RAM usage
# Windows: Task Manager
# Mac: Activity Monitor
# Linux: free -h
```

### "Metadata file corrupted"

**Problem:** Vector store metadata is invalid

**Solution:**
```bash
# Remove and recreate
rm -rf vector_store/
python main.py --setup
```

## API Key Issues

### "GROQ_API_KEY not set"

**Problem:** Environment variable not configured

**Solutions:**

**Mac/Linux:**
```bash
# Set temporarily (this session only)
export GROQ_API_KEY='your-actual-key'

# Verify
echo $GROQ_API_KEY

# Set permanently (add to ~/.bashrc or ~/.zshrc)
echo "export GROQ_API_KEY='your-key'" >> ~/.bashrc
source ~/.bashrc
```

**Windows (PowerShell):**
```powershell
# Set temporarily
$env:GROQ_API_KEY='your-actual-key'

# Verify
echo $env:GROQ_API_KEY

# Set permanently (requires admin)
[Environment]::SetEnvironmentVariable("GROQ_API_KEY", "your-key", "User")
```

**Windows (Command Prompt):**
```cmd
setx GROQ_API_KEY "your-actual-key"
```

### "Invalid API key" / "401 Unauthorized"

**Problem:** Wrong API key

**Solutions:**
```bash
# Check key is correct
echo $GROQ_API_KEY

# Verify at https://console.groq.com/
# Get a new key if needed

# Test connection
curl -H "Authorization: Bearer $GROQ_API_KEY" https://api.groq.com/openai/v1/models
```

### "Quota exceeded" / "Rate limit"

**Problem:** Too many requests too fast

**Solutions:**
- Groq free tier: 30 requests/minute
- Wait a minute and try again
- Upgrade to higher tier (if needed)
- Switch to Ollama (no limits)

## Ollama Issues

### "Ollama is not running"

**Problem:** Ollama server is down

**Solutions:**

**Windows:**
```powershell
# Check system tray for Ollama
# Restart it or run:
ollama run mistral
```

**Mac:**
```bash
# Start Ollama
brew services start ollama

# Or run directly
ollama run mistral
```

**Linux:**
```bash
# Start service
sudo systemctl start ollama

# Or run directly
ollama run mistral
```

### "Connection refused: localhost:11434"

**Problem:** Ollama is not listening

**Solution:**
```bash
# Start Ollama in a new terminal
ollama serve

# In another terminal, run your RAG app
python main.py --chat
```

### "Model not found"

**Problem:** Model not installed

**Solution:**
```bash
# List available models
ollama list

# Pull a model
ollama pull mistral
# or
ollama pull llama2

# Run it
ollama run mistral
```

### "Slow generation"

**Problem:** Model is slow

**Solutions:**
```bash
# Use faster model
ollama run neural-chat

# Or switch to Groq (much faster)
# Edit config.py: LLM_PROVIDER = "groq"

# Add RAM to system
# Or use smaller model
```

## CLI Issues

### "Command not found: python"

**Problem:** Python not in PATH

**Solution:**
```bash
# Use python3
python3 main.py --setup

# Or add Python to PATH
# Windows: Reinstall Python, check "Add Python to PATH"
# Mac/Linux: which python3
```

### "No module named '__main__'"

**Problem:** File structure issue

**Solution:**
```bash
# Check you're in correct directory
pwd  # Mac/Linux
cd  # Windows

# Should be in rag_system/ folder
ls -la  # Should see main.py, config.py, etc.

# Run from correct location
python main.py --setup
```

### "Vector store not loaded"

**Problem:** Index doesn't exist or corrupted

**Solution:**
```bash
# Recreate index
python main.py --setup

# Check files exist
ls -la vector_store/
# Should have: faiss_index, metadata.json
```

## Web UI (Streamlit) Issues

### "Failed to start Streamlit"

**Problem:** Port in use or permission issue

**Solutions:**
```bash
# Use different port
streamlit run app.py --server.port 8502

# Or find what's using port 8501
# Windows: netstat -ano | findstr :8501
# Mac/Linux: lsof -i :8501
```

### "Can't open browser at http://localhost:8501"

**Problem:** Firewall or network issue

**Solution:**
```bash
# Try http://127.0.0.1:8501 instead
# Check firewall settings
# Restart Streamlit with:
streamlit run app.py --server.headless true
```

### "Vector store not loaded in UI"

**Problem:** Index file missing or wrong path

**Solution:**
```bash
# Check index exists
ls -la vector_store/

# Recreate if missing
python main.py --setup

# Reload the browser
```

### "Slow UI response"

**Problem:** Too many context chunks or slow LLM

**Solutions:**
- Reduce context chunks slider (1-3)
- Switch to faster LLM (Groq)
- Check system resources (RAM, CPU)

## Generation/Answer Issues

### "Empty or no response from LLM"

**Problem:** LLM not responding

**Solutions:**
```bash
# For Groq:
- Check API key is valid
- Check rate limit (30/min)
- Check internet connection

# For Ollama:
- Check Ollama is running
- Try: ollama run mistral
- Check localhost:11434 is accessible

# For HuggingFace:
- Check token is valid
- Check free tier limits
```

### "Wrong or irrelevant answers"

**Problem:** Retrieved context not relevant

**Solutions:**
```bash
# Increase chunk size in config.py
CHUNK_SIZE = 1500

# Increase context retrieval
SEARCH_K = 10

# Check if PDF is indexed
python main.py --stats

# Try different question wording
```

### "Response is cut off"

**Problem:** Max tokens reached

**Solution:**
```python
# In config.py, increase:
MAX_TOKENS = 2000  # was 1000
```

## Performance Issues

### "Indexing is very slow"

**Problem:** PDF has many pages or PC is slow

**Solutions:**
```python
# In config.py, increase chunk size
CHUNK_SIZE = 2000  # was 1000

# Reduces number of vectors
# Faster indexing, but less granular
```

### "Search is slow"

**Problem:** Too many vectors

**Solution:**
```python
# Reduce context chunks in config.py
SEARCH_K = 3  # was 5

# Or increase chunk size (fewer vectors)
CHUNK_SIZE = 2000
```

### "Generation is slow"

**Problem:** Using slow LLM

**Solutions:**
```bash
# Switch to Groq (FASTEST - free)
export GROQ_API_KEY='your-key'
# In config.py: LLM_PROVIDER = "groq"

# Or use faster Ollama model
ollama run neural-chat

# Reduce MAX_TOKENS
MAX_TOKENS = 500  # was 1000
```

### "High memory usage"

**Problem:** Too many embeddings or large model

**Solutions:**
```bash
# Check RAM
free -h  # Linux
vm_stat  # Mac
Get-WmiObject Win32_OperatingSystem  # Windows

# Reduce chunk overlap
CHUNK_OVERLAP = 50  # was 200

# Use minimal requirements
pip install -r requirements-minimal.txt
```

## Data/Privacy Issues

### "Can't load PDF"

**Problem:** PDF is corrupted or encrypted

**Solution:**
```bash
# Check PDF
file data/book.pdf

# Try with different PDF
cp /other/book.pdf data/book.pdf
python main.py --setup
```

### "Privacy concerns with API"

**Problem:** Don't want data sent to servers

**Solution:**
```bash
# Use Ollama (completely local)
# In config.py:
LLM_PROVIDER = "ollama"

# Everything stays on your machine
# No data sent anywhere
```

## Still Having Issues?

1. **Check the logs:**
   ```bash
   # Check for error messages
   python main.py --setup 2>&1 | tee setup.log
   ```

2. **Verify requirements:**
   ```bash
   pip show langchain
   pip show faiss-cpu
   ```

3. **Try minimal setup:**
   ```bash
   pip install -r requirements-minimal.txt
   python main.py --setup
   python main.py --query "test"
   ```

4. **Check documentation:**
   - README.md - Full guide
   - QUICKSTART.md - Quick setup
   - INSTALLATION.md - Installation details

5. **Common Solutions:**
   - Restart terminal
   - Deactivate/reactivate venv
   - Clear cache: `pip cache purge`
   - Reinstall: `pip install -r requirements.txt --force-reinstall`

---

**Most common fix: Restart terminal and reactivate virtual environment**

```bash
# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```
