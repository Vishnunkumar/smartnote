from fastmcp import FastMCP

from repository.notes_repo import NotesRepository
from service.notes_service import NotesService

repo = NotesRepository()
service = NotesService(repo)

mcp = FastMCP("FastSemanticNotes")

@mcp.tool()
async def save_note(content: str):
    return service.save_note(content)

@mcp.tool()
async def search_notes(query: str):
    return service.search_notes(query)

@mcp.tool()
async def delete_note(note_id: str):
    return service.delete_note(note_id)

@mcp.tool()
async def list_notes():
    return service.list_notes()

@mcp.tool()
async def force_add(content: str):
    return service.force_add(content)

if __name__ == "__main__":
    mcp.run()