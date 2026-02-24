import json
import html
import streamlit as st
from fastmcp import Client


SERVER_URL =  "http://localhost:8080/mcp"

def duplicate_note(input: str):
    if input.startswith("Duplicate"):
        return input
    

async def save_note(note_input: str):
    async with Client(SERVER_URL) as client:
        result = await client.call_tool("save_note", {"content": note_input})
        if duplicate_note(result.content[0].text):
            st.warning(result.content[0].text)
        else:
            st.success("Note saved!")


async def force_add_note(note_input: str):
    async with Client(SERVER_URL) as client:
        result = await client.call_tool("force_add", {"content": note_input})
        st.success("Note force added!")


async def list_notes():
    async with Client(SERVER_URL) as client:
        notes = await client.call_tool("list_notes", {})
        if notes:
            render_notes(notes.structured_content["documents"])


async def show_note(note_input: str):
    async with Client(SERVER_URL) as client:
        result = await client.call_tool("search_notes", {"query": note_input})
        st.write("Matching Notes:")
        st.write(result)


def render_notes(documents):

    st.markdown("""
    <style>
        .note-card {
            padding: 16px;
            border-radius: 12px;
            background-color: black;
            margin-bottom: 12px;
            border: 1px solid #e0e0e0;
            transition: all 0.2s ease-in-out;
            position: relative;
        }

        .note-card:hover {
            transform: translateY(-4px);
            box-shadow: 0px 8px 20px rgba(0,0,0,0.1);
            background-color: lightgray;
        }

        .copy-btn {
            position: absolute;
            top: 12px;
            right: 12px;
            padding: 6px 10px;
            border-radius: 6px;
            border: none;
            background-color: #4CAF50;
            color: white;
            cursor: pointer;
            font-size: 12px;
        }

        .copy-btn:hover {
            background-color: #45a049;
        }
    </style>
    """, unsafe_allow_html=True)

    for i, doc in enumerate(documents):

        content = html.escape(doc)  # prevent breaking HTML

        st.markdown(f"""
        <div class="note-card">
            <button class="copy-btn" onclick="copyToClipboard_{i}()">Copy</button>
            <div id="note-content-{i}">
                {content}
            </div>
        </div>

        <script>
            function copyToClipboard_{i}() {{
                var text = document.getElementById("note-content-{i}").innerText;
                navigator.clipboard.writeText(text);
            }}
        </script>
        """, unsafe_allow_html=True)
