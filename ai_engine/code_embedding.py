import torch
from transformers import AutoTokenizer, AutoModel
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Tuple

class CodeEmbedding:
    """
    Generate code embeddings using CodeBERT and GraphCodeBERT
    for semantic code understanding
    """
    
    def __init__(self, model_name: str = "microsoft/codebert-base"):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.loaded = False
    
    def load_model(self):
        """Load the embedding model"""
        if self.loaded:
            return
        
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModel.from_pretrained(self.model_name)
            self.model.to(self.device)
            self.model.eval()
            self.loaded = True
            print(f"✓ {self.model_name} loaded successfully")
        except Exception as e:
            print(f"Error loading embedding model: {e}")
    
    def encode(self, code: str, max_length: int = 512) -> np.ndarray:
        """
        Generate embedding vector for code
        
        Args:
            code: Source code string
            max_length: Maximum sequence length
            
        Returns:
            Embedding vector as numpy array
        """
        if not self.loaded:
            self.load_model()
        
        # Tokenize
        inputs = self.tokenizer(
            code,
            return_tensors="pt",
            max_length=max_length,
            truncation=True,
            padding="max_length"
        )
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        # Generate embedding
        with torch.no_grad():
            outputs = self.model(**inputs)
            # Use mean pooling of last hidden state
            embedding = outputs.last_hidden_state.mean(dim=1)
        
        return embedding.cpu().numpy()[0]
    
    def batch_encode(self, codes: List[str], max_length: int = 512) -> np.ndarray:
        """
        Generate embeddings for multiple code snippets
        
        Args:
            codes: List of source code strings
            max_length: Maximum sequence length
            
        Returns:
            Array of embedding vectors
        """
        if not self.loaded:
            self.load_model()
        
        embeddings = []
        for code in codes:
            embedding = self.encode(code, max_length)
            embeddings.append(embedding)
        
        return np.array(embeddings)
    
    def similarity(self, code1: str, code2: str) -> float:
        """
        Calculate cosine similarity between two code snippets
        
        Args:
            code1: First code snippet
            code2: Second code snippet
            
        Returns:
            Similarity score between -1 and 1
        """
        emb1 = self.encode(code1)
        emb2 = self.encode(code2)
        
        # Cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        return float(similarity)
    
    def find_similar_patterns(
        self, 
        code: str, 
        pattern_database: List[Tuple[str, str]]
    ) -> List[Tuple[str, str, float]]:
        """
        Find similar code patterns from a database
        
        Args:
            code: Code to analyze
            pattern_database: List of (pattern_code, description) tuples
            
        Returns:
            List of (pattern_code, description, similarity_score)
        """
        code_emb = self.encode(code)
        results = []
        
        for pattern_code, description in pattern_database:
            pattern_emb = self.encode(pattern_code)
            similarity = np.dot(code_emb, pattern_emb) / (
                np.linalg.norm(code_emb) * np.linalg.norm(pattern_emb)
            )
            results.append((pattern_code, description, float(similarity)))
        
        # Sort by similarity (descending)
        results.sort(key=lambda x: x[2], reverse=True)
        return results
    
    def cluster_code_snippets(self, codes: List[str]) -> List[List[int]]:
        """
        Cluster similar code snippets
        
        Args:
            codes: List of code snippets
            
        Returns:
            List of clusters (each cluster is a list of indices)
        """
        from sklearn.cluster import KMeans
        
        embeddings = self.batch_encode(codes)
        
        # Determine optimal number of clusters (or use a default)
        n_clusters = min(5, len(codes))
        
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        labels = kmeans.fit_predict(embeddings)
        
        # Group indices by cluster
        clusters = [[] for _ in range(n_clusters)]
        for idx, label in enumerate(labels):
            clusters[label].append(idx)
        
        return clusters
