import json
import streamlit as st
import asyncio
import logging
from fastmcp import Client
from utils.frontend_utils import save_note, force_add_note, list_notes, show_note



st.title(":rainbow[SmartNote]")
st.subheader(":blue[Your personal semantic note-taking app, no more duplicates, just smart notes!]", divider=True)

SERVER_URL ="http://localhost:8080/mcp"

note_input = st.text_area("Write your note here...")
if st.button("Save Note"):
    asyncio.run(save_note(note_input))
    logging.info(f"Note saved")


force_add_button = st.button("Force Add Note")
if force_add_button:
    asyncio.run(force_add_note(note_input))
    logging.info(f"Note force added")


show_notes = st.button("Show Notes")
if show_notes:
    asyncio.run(list_notes())
