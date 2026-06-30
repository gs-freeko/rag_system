import logging
import os
import requests
from typing import List, Tuple, Optional
from config import (
    SEARCH_K, TEMPERATURE, MAX_TOKENS, LLM_PROVIDER,
    GROQ_API_ENDPOINT, GROQ_MODEL, OLLAMA_ENDPOINT, 
    OLLAMA_MODEL, HUGGINGFACE_ENDPOINT, HUGGINGFACE_MODEL
)
from vector_store import VectorStore

logger = logging.getLogger(__name__)

class RAGEngine:
    """Retrieval-Augmented Generation engine."""
    
    def __init__(self, vector_store: VectorStore, llm_provider: str = LLM_PROVIDER):
        """Initialize RAG engine.
        
        Args:
            vector_store: VectorStore instance for retrieval
            llm_provider: LLM provider to use ("groq", "ollama", or "huggingface")
        """
        self.vector_store = vector_store
        self.llm_provider = llm_provider
        self.api_key = os.getenv("GROQ_API_KEY")
        self.hf_token = os.getenv("HUGGINGFACE_API_KEY")
        
        logger.info(f"RAG Engine initialized with provider: {llm_provider}")
    
    def retrieve(self, query: str, k: int = SEARCH_K) -> List[Tuple[str, float]]:
        """Retrieve relevant chunks from vector store.
        
        Args:
            query: Query text
            k: Number of chunks to retrieve
            
        Returns:
            List of (chunk_text, relevance_score) tuples
        """
        results = self.vector_store.search(query, k=k)
        return results
    
    def _call_groq(self, prompt: str) -> str:
        """Call Groq API."""

        if not self.api_key:
            logger.warning("GROQ_API_KEY not found.")
            return self._fallback_response()

        url = GROQ_API_ENDPOINT

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
    }

        payload = {
            "model": GROQ_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that answers questions only using the supplied context."
                },
                {
                    "role": "user",
                    "content": prompt
            }
        ],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS
    }

        try:
            response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=60
        )

            print("\n========== GROQ RESPONSE ==========")
            print("Status:", response.status_code)
            print(response.text)
            print("===================================\n")

            response.raise_for_status()

            result = response.json()
            return result["choices"][0]["message"]["content"]

        except Exception as e:
            logger.error(f"Groq Error: {e}")

            if 'response' in locals():
                logger.error(response.text)

        return self._fallback_response()
    
    def _call_ollama(self, prompt: str) -> str:
        """Call Ollama API (completely free, runs locally).
        
        Installation: https://ollama.ai
        Models: mistral, llama2, neural-chat, openchat, etc.
        Start: ollama run mistral
        
        Args:
            prompt: Prompt to send to LLM
            
        Returns:
            Generated response
        """
        try:
            payload = {
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "temperature": TEMPERATURE,
                "stream": False
            }
            
            response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "No response from Ollama")
        
        except requests.exceptions.ConnectionError:
            logger.error("Ollama is not running. Start it with: ollama run mistral")
            return self._fallback_response()
        except Exception as e:
            logger.error(f"Error calling Ollama: {e}")
            return self._fallback_response()
    
    def _call_huggingface(self, prompt: str) -> str:
        """Call HuggingFace Inference API (free tier available).
        
        API: https://huggingface.co/inference-api
        Free tier: Limited requests, but no credit card required for testing
        
        Args:
            prompt: Prompt to send to LLM
            
        Returns:
            Generated response
        """
        if not self.hf_token:
            logger.warning("HUGGINGFACE_API_KEY not set. Get free token from https://huggingface.co/settings/tokens")
            return self._fallback_response()
        
        try:
            url = HUGGINGFACE_ENDPOINT.format(model=HUGGINGFACE_MODEL)
            headers = {"Authorization": f"Bearer {self.hf_token}"}
            
            payload = {
                "inputs": prompt,
                "parameters": {
                    "temperature": TEMPERATURE,
                    "max_new_tokens": MAX_TOKENS
                }
            }
            
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get("generated_text", "No response")
            return str(result)
        
        except Exception as e:
            logger.error(f"Error calling HuggingFace API: {e}")
            return self._fallback_response()
    
    def _fallback_response(self) -> str:
        """Return fallback response when API is not available."""
        return """
Note: LLM API not configured. 
To use this RAG system, please choose one of these FREE options:

1. **GROQ (Recommended - Fastest)**
   - Visit: https://console.groq.com/
   - Get free API key (no credit card needed)
   - Set: export GROQ_API_KEY='your-key'
   - Speed: Very fast inference with free tier
   - Limit: 30 requests/minute

2. **OLLAMA (Completely Free - Offline)**
   - Install: https://ollama.ai
   - Run: ollama run mistral
   - No API key needed
   - Runs completely locally

3. **HuggingFace (Free Tier)**
   - Visit: https://huggingface.co/settings/tokens
   - Get free API key
   - Set: export HUGGINGFACE_API_KEY='your-token'
   - Limited free tier requests

The retrieval system is working! Set up an LLM API above to enable generation.
"""
    
    def generate(self, context: List[str], query: str) -> str:
        """Generate answer using LLM with retrieved context.
        
        Args:
            context: List of retrieved context chunks
            query: Original query
            
        Returns:
            Generated answer
        """
        # Build context string
        context_str = "\n\n---\n\n".join(context)
        
        # Build prompt
        prompt = f"""Based on the following context from a system design guide, answer the question.

Context:
{context_str}

Question: {query}

Answer:"""
        
        # Call appropriate LLM
        if self.llm_provider == "groq":
            return self._call_groq(prompt)
        elif self.llm_provider == "ollama":
            return self._call_ollama(prompt)
        elif self.llm_provider == "huggingface":
            return self._call_huggingface(prompt)
        else:
            logger.error(f"Unknown LLM provider: {self.llm_provider}")
            return self._fallback_response()
    
    def query(self, question: str, k: int = SEARCH_K) -> dict:
        """Execute full RAG pipeline.
        
        Args:
            question: User question
            k: Number of chunks to retrieve
            
        Returns:
            Dictionary with retrieved context and generated answer
        """
        logger.info(f"Processing query: {question}")
        
        # Retrieve
        retrieved = self.retrieve(question, k=k)
        context_chunks = [text for text, _ in retrieved]
        
        # Generate
        answer = self.generate(context_chunks, question)
        
        return {
            "question": question,
            "answer": answer,
            "context": context_chunks,
            "retrieval_scores": [score for _, score in retrieved]
        }
    
    def interactive_chat(self):
        """Interactive chat interface."""
        print("\n" + "="*60)
        print("RAG System - Interactive Chat")
        print("="*60)
        print("Type 'quit' or 'exit' to stop\n")
        
        while True:
            try:
                question = input("You: ").strip()
                
                if question.lower() in ["quit", "exit"]:
                    print("Goodbye!")
                    break
                
                if not question:
                    continue
                
                print("\nProcessing...")
                result = self.query(question)
                
                print(f"\nAnswer:\n{result['answer']}\n")
                
                if input("Show context? (y/n): ").lower() == "y":
                    for i, ctx in enumerate(result['context'], 1):
                        print(f"\n[Context {i}]")
                        print(ctx[:300] + "..." if len(ctx) > 300 else ctx)
                
                print("\n" + "-"*60 + "\n")
            
            except KeyboardInterrupt:
                print("\n\nInterrupted. Goodbye!")
                break
            except Exception as e:
                logger.error(f"Error in chat: {e}")
                print(f"Error: {e}\n")
