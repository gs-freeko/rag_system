#!/usr/bin/env python3
"""Streamlit web interface for RAG system."""

import streamlit as st
import logging
from pathlib import Path
from config import VECTOR_STORE_PATH, METADATA_PATH, LOG_LEVEL
from vector_store import VectorStore
from rag_engine import RAGEngine

# Setup logging
logging.basicConfig(level=getattr(logging, LOG_LEVEL))
logger = logging.getLogger(__name__)

# Page config
st.set_page_config(
    page_title="System Design RAG",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #555;
        margin-bottom: 2rem;
    }
    .context-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .answer-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-left: 4px solid #1f77b4;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "rag_engine" not in st.session_state:
    st.session_state.rag_engine = None
if "index_loaded" not in st.session_state:
    st.session_state.index_loaded = False

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    
    # Check vector store
    index_exists = Path(VECTOR_STORE_PATH).exists()
    
    if index_exists:
        st.success("✅ Vector store found")
        
        if st.button("🔄 Reload Vector Store"):
            st.session_state.vector_store = None
            st.session_state.rag_engine = None
            st.session_state.index_loaded = False
            st.rerun()
    else:
        st.warning("⚠️ Vector store not found")
        st.info("Please run: `python main.py --setup` to create the index")
    
    st.markdown("---")
    st.markdown("### 📋 About")
    st.markdown("""
    This is a **Retrieval-Augmented Generation (RAG)** system for the 
    ByteByteGo System Design Guide.
    
    **Features:**
    - Fast semantic search using FAISS
    - Multiple free LLM options
    - Context-aware answers
    """)
    
    st.markdown("---")
    st.markdown("### 🔧 Setup Instructions")
    with st.expander("View Setup Guide"):
        st.markdown("""
        1. **Install dependencies:**
           ```bash
           pip install -r requirements.txt
           ```
        
        2. **Copy your PDF:**
           ```bash
           mkdir -p data
           cp your-book.pdf data/book.pdf
           ```
        
        3. **Create index:**
           ```bash
           python main.py --setup
           ```
        
        4. **Choose LLM provider:**
           
           **Option A: Groq (Recommended)**
           - Get key: https://console.groq.com/
           - Set: `export GROQ_API_KEY='your-key'`
           
           **Option B: Ollama (Local)**
           - Install: https://ollama.ai
           - Run: `ollama run mistral`
           - No API key needed!
           
           **Option C: HuggingFace**
           - Get token: https://huggingface.co/settings/tokens
           - Set: `export HUGGINGFACE_API_KEY='your-token'`
        
        5. **Run this app:**
           ```bash
           streamlit run app.py
           ```
        """)


# Main content
st.markdown('<h1 class="main-header">🏗️ System Design RAG</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Ask questions about System Design, Architecture, and more</p>',
    unsafe_allow_html=True
)

# Load vector store if needed
if not st.session_state.index_loaded:
    if index_exists:
        with st.spinner("Loading vector store..."):
            try:
                vector_store = VectorStore()
                if vector_store.load_index(str(VECTOR_STORE_PATH), str(METADATA_PATH)):
                    st.session_state.vector_store = vector_store
                    st.session_state.rag_engine = RAGEngine(vector_store)
                    st.session_state.index_loaded = True
                    st.success("✅ Vector store loaded!")
                else:
                    st.error("Failed to load vector store")
            except Exception as e:
                st.error(f"Error loading vector store: {e}")
                logger.error(f"Error: {e}")
    else:
        st.error("Vector store not found. Run the setup first!")

# Main interface
if st.session_state.index_loaded and st.session_state.rag_engine:
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        user_question = st.text_input(
            "Ask a question:",
            placeholder="e.g., What is microservices architecture?",
            label_visibility="collapsed"
        )
    
    with col2:
        search_k = st.slider(
            "Context chunks",
            min_value=1,
            max_value=10,
            value=5,
            label_visibility="collapsed"
        )
    
    if user_question:
        with st.spinner("🔍 Searching and generating answer..."):
            try:
                result = st.session_state.rag_engine.query(user_question, k=search_k)
                
                # Display answer
                st.markdown("### 💡 Answer")
                st.markdown(f'<div class="answer-box">{result["answer"]}</div>', 
                           unsafe_allow_html=True)
                
                # Display context
                st.markdown("### 📚 Retrieved Context")
                
                context_col1, context_col2 = st.columns(2)
                
                with context_col1:
                    show_context = st.checkbox("Show context chunks", value=True)
                
                with context_col2:
                    show_scores = st.checkbox("Show similarity scores", value=False)
                
                if show_context:
                    for i, (ctx, score) in enumerate(
                        zip(result['context'], result['retrieval_scores']), 1
                    ):
                        with st.expander(f"📄 Context {i}" + 
                                        (f" (Score: {score:.4f})" if show_scores else "")):
                            st.write(ctx)
                
                # Statistics
                st.markdown("### 📊 Statistics")
                stat_col1, stat_col2, stat_col3 = st.columns(3)
                
                with stat_col1:
                    st.metric("Context Chunks", len(result['context']))
                
                with stat_col2:
                    avg_score = sum(result['retrieval_scores']) / len(result['retrieval_scores'])
                    st.metric("Avg Relevance", f"{avg_score:.4f}")
                
                with stat_col3:
                    best_score = min(result['retrieval_scores'])
                    st.metric("Best Match", f"{best_score:.4f}")
            
            except Exception as e:
                st.error(f"Error processing query: {e}")
                logger.error(f"Error: {e}")
    
    else:
        # Show example questions
        st.markdown("### 💬 Example Questions")
        
        examples = [
            "What is microservices architecture?",
            "How does load balancing work?",
            "What are the benefits of REST API?",
            "Explain database sharding",
            "What is a CDN and why is it used?",
            "How does OAuth 2.0 work?",
            "What is Docker and containerization?",
            "Explain ACID properties",
        ]
        
        cols = st.columns(2)
        for i, example in enumerate(examples):
            col = cols[i % 2]
            if col.button(example, key=f"example_{i}", use_container_width=True):
                st.session_state.example_question = example
                st.rerun()
        
        # Vector store stats
        st.markdown("### 📈 Vector Store Info")
        try:
            stats = st.session_state.vector_store.get_stats()
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Vectors", stats['total_vectors'])
            
            with col2:
                st.metric("Embedding Dimension", stats['embedding_dim'])
            
            with col3:
                st.metric("Metadata Entries", stats['metadata_count'])
        except:
            pass

else:
    st.warning("⚠️ Vector store not loaded. Please check the setup instructions in the sidebar.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #999; font-size: 0.9rem;">
    Built with LangChain, FAISS, and Streamlit | Free LLM APIs (Groq, Ollama, HuggingFace)
</div>
""", unsafe_allow_html=True)
