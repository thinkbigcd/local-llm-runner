"""
embeddings module
"""
from typing import List, Optional
import numpy as np


class Embedder:
    """generate embeddings for text"""
    
    def __init__(self, model_name: str = "default"):
        self.model_name = model_name
        self._model = None
    
    def load(self):
        """load the embedding model"""
        self._model = True  # placeholder
    
    def embed(self, texts: List[str]) -> List[List[float]]:
        """generate embeddings"""
        if not self._model:
            self.load()
        # placeholder embeddings
        return [[0.1] * 384 for _ in texts]
    
    def embed_single(self, text: str) -> List[float]:
        """embed single text"""
        return self.embed([text])[0]


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """compute cosine similarity"""
    a = np.array(a)
    b = np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
