#!/usr/bin/env python3
"""CLI interface for RAG system."""

import logging
import argparse
import sys
from pathlib import Path
from config import PDF_FILE, VECTOR_STORE_PATH, METADATA_PATH, LOG_LEVEL
from pdf_processor import PDFProcessor
from vector_store import setup_vector_store
from rag_engine import RAGEngine

# Setup logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_index(pdf_path: str, force: bool = False):
    """Setup vector index from PDF.
    
    Args:
        pdf_path: Path to PDF file
        force: Force recreation of index
    """
    logger.info(f"Setting up index from {pdf_path}")
    
    # Extract and chunk PDF
    processor = PDFProcessor()
    chunks, texts = processor.process_pdf(pdf_path)
    
    # Create vector store
    vector_store = setup_vector_store(texts, force_recreate=force)
    
    # Print stats
    stats = vector_store.get_stats()
    print("\n" + "="*60)
    print("Vector Store Created Successfully!")
    print("="*60)
    print(f"Total vectors: {stats['total_vectors']}")
    print(f"Embedding dimension: {stats['embedding_dim']}")
    print(f"Model: Sentence-Transformers (all-MiniLM-L6-v2)")
    print(f"Index saved to: {VECTOR_STORE_PATH}")
    print("="*60 + "\n")


def query_mode(question: str, show_context: bool = False):
    """Execute single query.
    
    Args:
        question: Query text
        show_context: Whether to show retrieved context
    """
    # Load vector store
    vector_store = __import__('vector_store').VectorStore()
    if not vector_store.load_index(str(VECTOR_STORE_PATH), str(METADATA_PATH)):
        print("Error: Vector store not found. Run 'python main.py --setup' first.")
        sys.exit(1)
    
    # Create RAG engine and query
    rag = RAGEngine(vector_store)
    result = rag.query(question)
    
    print("\n" + "="*60)
    print("ANSWER")
    print("="*60)
    print(result['answer'])
    print("="*60)
    
    if show_context:
        print("\nRETRIEVED CONTEXT:")
        print("-"*60)
        for i, ctx in enumerate(result['context'], 1):
            score = result['retrieval_scores'][i-1]
            print(f"\n[Context {i}] (Similarity Score: {score:.4f})")
            print(ctx[:500] + "..." if len(ctx) > 500 else ctx)
        print("\n")


def interactive_mode():
    """Enter interactive chat mode."""
    # Load vector store
    vector_store = __import__('vector_store').VectorStore()
    if not vector_store.load_index(str(VECTOR_STORE_PATH), str(METADATA_PATH)):
        print("Error: Vector store not found. Run 'python main.py --setup' first.")
        sys.exit(1)
    
    # Create RAG engine and start chat
    rag = RAGEngine(vector_store)
    rag.interactive_chat()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="RAG System for System Design Guide",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Setup: Index the PDF
  python main.py --setup
  
  # Query: Ask a single question
  python main.py --query "What is microservices architecture?" --context
  
  # Chat: Interactive conversation
  python main.py --chat
  
  # Setup from custom PDF
  python main.py --setup --pdf /path/to/book.pdf
        """
    )
    
    parser.add_argument(
        "--setup",
        action="store_true",
        help="Setup and index the PDF"
    )
    
    parser.add_argument(
        "--pdf",
        type=str,
        default=str(PDF_FILE),
        help="Path to PDF file (for --setup)"
    )
    
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force recreation of vector index"
    )
    
    parser.add_argument(
        "--query",
        type=str,
        help="Execute a single query"
    )
    
    parser.add_argument(
        "--context",
        action="store_true",
        help="Show retrieved context (use with --query)"
    )
    
    parser.add_argument(
        "--chat",
        action="store_true",
        help="Interactive chat mode"
    )
    
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show vector store statistics"
    )
    
    args = parser.parse_args()
    
    # No arguments provided
    if not any([args.setup, args.query, args.chat, args.stats]):
        parser.print_help()
        sys.exit(0)
    
    # Setup
    if args.setup:
        setup_index(args.pdf, force=args.force)
    
    # Query
    if args.query:
        query_mode(args.query, show_context=args.context)
    
    # Chat
    if args.chat:
        interactive_mode()
    
    # Stats
    if args.stats:
        try:
            vector_store = __import__('vector_store').VectorStore()
            vector_store.load_index(str(VECTOR_STORE_PATH), str(METADATA_PATH))
            stats = vector_store.get_stats()
            
            print("\nVector Store Statistics:")
            print("="*60)
            for key, value in stats.items():
                print(f"{key}: {value}")
            print("="*60 + "\n")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
