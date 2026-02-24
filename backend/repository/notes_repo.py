import datetime
import uuid
import chromadb
from embeddings.fastembed_fn import FastEmbedFunction

class NotesRepository:
    def __init__(self, db_path: str = "./fast_notes_db"):
        client = chromadb.PersistentClient(path=db_path)
        self.collection = client.get_or_create_collection(
            name="private_knowledge",
            embedding_function=FastEmbedFunction(),
        )

    def add(self, content: str, note_id: str):
        if not note_id:
            note_id = str(uuid.uuid4())
        
        self.collection.add(
            documents=[content],
            ids=[note_id],
            metadatas=[{
                "created_at": datetime.datetime.now().isoformat(),
                "content_length": len(content)
            }]
        )
        return note_id

    def query(self, text: str, n_results: int = 3):
        return self.collection.query(
            query_texts=[text],
            n_results=n_results,
            include=["documents", "distances"],
        )

    def delete(self, note_id: str):
        self.collection.delete(ids=[note_id])

    def list_all(self):
        result = self.collection.get(include=["documents", "metadatas"])
        
        return {
            "documents": result.get("documents", []),
            "metadatas": result.get("metadatas", [])
        }
