import json
from fastembed import TextEmbedding
from chromadb import Documents, EmbeddingFunction, Embeddings


class FastEmbedFunction(EmbeddingFunction):
    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5"):
        self.model = TextEmbedding(model_name=model_name)

    def __call__(self, input: Documents) -> Embeddings:
        return [e.tolist() for e in self.model.embed(input)]
