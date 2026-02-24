import uuid
from repository.notes_repo import NotesRepository


class NotesService:
    DUPLICATE_THRESHOLD = 0.35

    def __init__(self, repo: NotesRepository):
        self.repo = repo

    def save_note(self, content: str) -> str:
        results = self.repo.query(content, n_results=1)

        if not results["documents"][0]:
            note_id = str(uuid.uuid4())
            self.repo.add(content, note_id)
            return f"Note saved. id={note_id}"

        distance = results["distances"][0][0]
        if distance < self.DUPLICATE_THRESHOLD:
            existing = results["documents"][0][0]
            return f"Duplicate detected. Existing: {existing}"

        note_id = str(uuid.uuid4())
        self.repo.add(content, note_id)
        return f"Note saved. id={note_id}"
    
    def force_add(self, content: str) -> str:
        note_id = str(uuid.uuid4())
        self.repo.add(content, note_id)
        return f"Note force added. id={note_id}"


    def search_notes(self, query: str) -> str:
        results = self.repo.query(query, n_results=3)

        if not results["documents"][0]:
            return "No results."

        return "\n".join(results["documents"][0])

    def delete_note(self, note_id: str) -> str:
        self.repo.delete(note_id)
        return "Deleted."

    def list_notes(self) -> str:
        notes = self.repo.list_all()
        if notes:
            return notes
