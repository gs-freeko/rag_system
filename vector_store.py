import logging
import json
from pathlib import Path
from typing import List, Tuple

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from config import (
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSION,
    VECTOR_STORE_PATH,
    METADATA_PATH,
    SEARCH_K,
)

logger = logging.getLogger(__name__)


class VectorStore:
    """Manage vector embeddings and similarity search using FAISS."""

    def __init__(self, model_name: str = EMBEDDING_MODEL):

        logger.info(f"Loading embedding model: {model_name}")

        self.model = SentenceTransformer(model_name)
        self.embedding_dim = EMBEDDING_DIMENSION

        # Ensure config matches model
        model_dim = self.model.get_sentence_embedding_dimension()

        if model_dim != self.embedding_dim:
            logger.warning(
                f"Embedding dimension mismatch "
                f"(config={self.embedding_dim}, model={model_dim}). "
                f"Using model dimension."
            )
            self.embedding_dim = model_dim

        self.index = None
        self.metadata = []

    def create_index(self, texts: List[str]):

        logger.info(f"Creating embeddings for {len(texts)} texts")

        # --------------------------
        # Validate texts
        # --------------------------
        if texts is None:
            raise ValueError("texts is None")

        texts = [t.strip() for t in texts if t and t.strip()]

        if len(texts) == 0:
            raise ValueError(
                "No text chunks available.\n"
                "Your PDF processor produced zero chunks."
            )

        # --------------------------
        # Create embeddings
        # --------------------------
        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            convert_to_numpy=True,
        )

        logger.info(f"Embedding shape = {embeddings.shape}")

        # --------------------------
        # Validate embeddings
        # --------------------------
        if embeddings.ndim != 2:
            raise ValueError(
                f"Invalid embedding shape {embeddings.shape}"
            )

        if embeddings.shape[0] == 0:
            raise ValueError(
                "Embedding model returned zero vectors."
            )

        if embeddings.shape[1] != self.embedding_dim:
            logger.warning(
                f"Embedding dimension changed to "
                f"{embeddings.shape[1]}"
            )
            self.embedding_dim = embeddings.shape[1]

        # --------------------------
        # Create FAISS Index
        # --------------------------
        self.index = faiss.IndexFlatL2(self.embedding_dim)

        self.index.add(
            embeddings.astype(np.float32)
        )

        self.metadata = texts

        logger.info(
            f"FAISS index created successfully "
            f"({self.index.ntotal} vectors)"
        )

    def save_index(self, index_path: str, metadata_path: str):

        if self.index is None:
            raise ValueError("Index not created.")

        Path(index_path).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        faiss.write_index(
            self.index,
            str(index_path),
        )

        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(
                self.metadata,
                f,
                indent=2,
                ensure_ascii=False,
            )

        logger.info("Vector store saved.")

    def load_index(self, index_path: str, metadata_path: str):

        try:

            if not Path(index_path).exists():
                logger.warning(
                    f"Index file not found: {index_path}"
                )
                return False

            self.index = faiss.read_index(
                str(index_path)
            )

            logger.info(
                f"Loaded index with {self.index.ntotal} vectors"
            )

            if Path(metadata_path).exists():

                with open(metadata_path, "r", encoding="utf-8") as f:
                    self.metadata = json.load(f)

                logger.info(
                    f"Loaded {len(self.metadata)} metadata entries"
                )

            return True

        except Exception as e:

            logger.exception(e)
            return False

    def search(self,
               query: str,
               k: int = SEARCH_K):

        if self.index is None:
            raise ValueError("Vector store not initialized.")

        if self.index.ntotal == 0:
            raise ValueError("Index is empty.")

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
        )

        distances, indices = self.index.search(
            query_embedding.astype(np.float32),
            min(k, self.index.ntotal),
        )

        results = []

        for idx, dist in zip(indices[0], distances[0]):

            if idx == -1:
                continue

            if idx >= len(self.metadata):
                continue

            results.append(
                (
                    self.metadata[idx],
                    float(dist),
                )
            )

        return results

    def get_stats(self):

        model_dim = self.model.get_sentence_embedding_dimension()

        return {
        # Original keys expected by main.py
        "total_vectors": self.index.ntotal if self.index else 0,
        "embedding_dim": self.embedding_dim,
        "model": model_dim,
        "metadata_count": len(self.metadata),

        # Additional compatibility keys
        "embedding_dimension": self.embedding_dim,
        "model_dimension": model_dim,
        "metadata": len(self.metadata),
    }


def setup_vector_store(
    texts: List[str],
    force_recreate: bool = False,
):

    store = VectorStore()

    if (
        not force_recreate
        and store.load_index(
            str(VECTOR_STORE_PATH),
            str(METADATA_PATH),
        )
    ):
        logger.info("Using existing vector store.")
        return store

    logger.info("Creating new vector store...")

    store.create_index(texts)

    store.save_index(
        str(VECTOR_STORE_PATH),
        str(METADATA_PATH),
    )

    return store