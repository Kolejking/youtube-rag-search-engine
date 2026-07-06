"""
Service responsible for storing and retrieving embeddings using FAISS.
"""

import os
import pickle

import faiss
import numpy as np


class VectorStoreService:
    """
    Service for managing the FAISS vector database.
    """

    def __init__(self):
        """
        Initialize paths and variables.
        """

        self.index = None
        self.metadata = []

        self.index_path = os.path.join(
            "vector_store",
            "faiss_index.bin"
        )

        self.metadata_path = os.path.join(
            "vector_store",
            "metadata.pkl"
        )

        os.makedirs(
            "vector_store",
            exist_ok=True
        )

    def create_index(self, dimension: int):
        """
        Create a new FAISS index.

        Args:
            dimension:
                Dimension of the embedding vectors.
        """

        self.index = faiss.IndexFlatL2(dimension)

    def add_embeddings(
        self,
        embeddings: np.ndarray,
        metadata: list
    ):
        """
        Add embeddings and metadata to the vector store.

        Args:
            embeddings:
                NumPy array containing embedding vectors.

            metadata:
                List containing metadata for each embedding.
        """

        if self.index is None:
            raise ValueError(
                "FAISS index has not been created."
            )

        if len(embeddings) != len(metadata):
            raise ValueError(
                "Number of embeddings and metadata entries must match."
            )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32
        )

        self.index.add(embeddings)

        self.metadata.extend(metadata)

    def save_index(self):
        """
        Save the FAISS index and metadata to disk.
        """

        if self.index is None:
            raise ValueError(
                "No FAISS index available to save."
            )

        faiss.write_index(
            self.index,
            self.index_path
        )

        with open(
            self.metadata_path,
            "wb"
        ) as file:

            pickle.dump(
                self.metadata,
                file
            )

    def load_index(self):
        """
        Load the FAISS index and metadata from disk.
        """

        if not os.path.exists(self.index_path):
            raise FileNotFoundError(
                "FAISS index file not found."
            )

        if not os.path.exists(self.metadata_path):
            raise FileNotFoundError(
                "Metadata file not found."
            )

        self.index = faiss.read_index(
            self.index_path
        )

        with open(
            self.metadata_path,
            "rb"
        ) as file:

            self.metadata = pickle.load(file)

    def similarity_search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 3
    ):
        """
        Perform similarity search on the FAISS index.

        Args:
            query_embedding:
                Embedding vector of the user's query.

            top_k:
                Number of similar chunks to retrieve.

        Returns:
            List of retrieved metadata.
        """

        if self.index is None:
            raise ValueError(
                "FAISS index has not been loaded."
            )

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        )

        # Ensure the query embedding is 2-dimensional.
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for index in indices[0]:

            if index != -1:
                results.append(
                    self.metadata[index]
                )

        return results