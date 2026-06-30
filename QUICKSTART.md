# ⚡ Quick Start Guide (Just 5 Minutes!)

## Step 1: Install (2 min)

```bash
# Setup environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

## Step 2: Add Your PDF (30 seconds)

```bash
mkdir -p data
cp /path/to/your-book.pdf data/book.pdf
```

## Step 3: Create Index (2 min)

```bash
python main.py --setup
```

Wait for it to complete...

## Step 4: Get Free API Key (1 min)

### Option A: Groq (FASTEST - Recommended ⭐)
1. Go to: https://console.groq.com/
2. Sign up (no credit card!)
3. Copy API key
4. Run: `export GROQ_API_KEY='paste-your-key-here'`
5. In `config.py`, set: `LLM_PROVIDER = "groq"`

### Option B: Ollama (Completely Local)
1. Download: https://ollama.ai
2. Run: `ollama run mistral`
3. In `config.py`, set: `LLM_PROVIDER = "ollama"`
4. No API key needed!

### Option C: HuggingFace (Free Tier)
1. Go to: https://huggingface.co/settings/tokens
2. Create token
3. Run: `export HUGGINGFACE_API_KEY='paste-your-token-here'`
4. In `config.py`, set: `LLM_PROVIDER = "huggingface"`

## Step 5: Run! (Choose One)

### Web Interface (Pretty UI)
```bash
streamlit run app.py
# Opens at http://localhost:8501
```

### Command Line (Simple)
```bash
# Single question
python main.py --query "What is microservices?"

# Or chat
python main.py --chat
```

## Done! 🎉

That's it! Your RAG system is ready.

## Example Questions to Try

- "What is microservices architecture?"
- "How does load balancing work?"
- "Explain database sharding"
- "What is Docker?"
- "What is ACID?"
- "How does OAuth 2.0 work?"

---

## Need Help?

| Issue | Solution |
|-------|----------|
| "Vector store not found" | Run `python main.py --setup` |
| "API key not working" | Make sure `export` command was run, check key is valid |
| "Ollama not responding" | Run `ollama run mistral` in another terminal |
| Slow? | Use Groq for fastest inference |

## All Features

```bash
# Setup custom PDF
python main.py --setup --pdf /path/to/book.pdf

# Query with context shown
python main.py --query "Your question" --context

# Interactive mode
python main.py --chat

# Web UI
streamlit run app.py

# Show stats
python main.py --stats

# Force recreate index
python main.py --setup --force
```

---

**Questions?** Check README.md for detailed docs.
