import logging
from pathlib import Path
from typing import List, Tuple
import json

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import CHUNK_SIZE, CHUNK_OVERLAP

logger = logging.getLogger(__name__)


class PDFProcessor:
    """Process PDF files and extract text chunks."""

    def __init__(self,
                 chunk_size: int = CHUNK_SIZE,
                 chunk_overlap: int = CHUNK_OVERLAP):

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def load_pdf(self, pdf_path: str):
        """Load PDF."""

        logger.info(f"Loading PDF from {pdf_path}")

        pdf_path = Path(pdf_path)

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")

        loader = PyPDFLoader(str(pdf_path))
        documents = loader.load()

        logger.info(f"Loaded {len(documents)} pages from PDF")

        if len(documents) == 0:
            raise ValueError("No pages found in PDF.")

        # Debug Information
        logger.info(
            f"First page length = {len(documents[0].page_content)}"
        )

        logger.info(
            f"First 200 chars:\n{repr(documents[0].page_content[:200])}"
        )

        empty_pages = sum(
            1 for doc in documents
            if not doc.page_content.strip()
        )

        logger.info(
            f"Empty pages: {empty_pages}/{len(documents)}"
        )

        return documents

    def chunk_documents(self, documents):
        """Split PDF into chunks."""

        logger.info(f"Chunking {len(documents)} pages")

        # Remove empty pages
        valid_docs = [
            doc for doc in documents
            if doc.page_content.strip()
        ]

        logger.info(
            f"Pages containing text: {len(valid_docs)}"
        )

        if len(valid_docs) == 0:
            raise ValueError(
                "The PDF contains no extractable text.\n"
                "Possible reasons:\n"
                "1. Scanned PDF\n"
                "2. Image-only PDF\n"
                "3. Corrupted PDF\n"
                "4. Password protected PDF"
            )

        chunks = self.text_splitter.split_documents(valid_docs)

        if len(chunks) == 0:
            raise ValueError(
                "Chunking produced zero chunks. "
                "Please check the PDF content."
            )

        # Remove blank chunks
        chunks = [
            chunk
            for chunk in chunks
            if chunk.page_content.strip()
        ]

        logger.info(f"Created {len(chunks)} chunks")

        for idx, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = idx
            chunk.metadata["source"] = chunk.metadata.get(
                "source",
                "unknown"
            )
            chunk.metadata["page"] = chunk.metadata.get(
                "page",
                0
            )

        return chunks

    def process_pdf(self, pdf_path: str):

        documents = self.load_pdf(pdf_path)

        chunks = self.chunk_documents(documents)

        texts = [
            chunk.page_content.strip()
            for chunk in chunks
            if chunk.page_content.strip()
        ]

        if len(texts) == 0:
            raise ValueError(
                "No text available for embedding."
            )

        logger.info(
            f"Processing complete: {len(texts)} chunks ready for embedding"
        )

        return chunks, texts

    @staticmethod
    def save_metadata(chunks, metadata_path):

        metadata = []

        for chunk in chunks:
            metadata.append({
                "chunk_id": chunk.metadata.get("chunk_id", 0),
                "page": chunk.metadata.get("page", 0),
                "source": chunk.metadata.get("source", "unknown"),
                "text_preview": chunk.page_content[:100]
            })

        Path(metadata_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)

        logger.info(
            f"Metadata saved to {metadata_path}"
        )


def extract_pdf_sample(pdf_path: str,
                       num_pages: int = 5):

    processor = PDFProcessor()

    docs = processor.load_pdf(pdf_path)

    text = ""

    for doc in docs[:num_pages]:
        text += doc.page_content
        text += "\n\n------PAGE BREAK------\n\n"

    return text