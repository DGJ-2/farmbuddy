from fastapi import FastAPI, File, UploadFile, HTTPException
import tempfile
import shutil
from fastapi.responses import StreamingResponse
import json
import os

from ai_agent.chatbot.chatbot import stream_chat_and_score
from ai_agent.journal.agent import journal_stream_chat_and_score
from ai_agent.vectordb.db_init import (search_journal_data, get_chat_context, search_general, get_last_n_interactions)
from ai_agent.vectordb.file_embedder import embed_file_to_vectorstore

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "hello world"}

@app.get("/chat")
async def chat(query: str, user: str, prev_score: int):
    journal = search_journal_data(query, user)
    chat = get_chat_context(query, user)
    knowledge = search_general(query)
    prev_chat, curr_turn = get_last_n_interactions(6, user)

    inputs = {
        "prev_score": prev_score,
        "journal": journal,
        "chat": chat,
        "user_input": query,
        "knowledge": knowledge,
        "prev_chat": prev_chat,
        "curr_turn": curr_turn
    }

    async def event_generator():
        async for item in stream_chat_and_score(inputs):
            if item["type"] == "chat_token":
                yield f"event: token\ndata: {item['data']}\n\n"
            elif item["type"] == "score":
                yield f"event: score\ndata: {json.dumps(item['data'])}\n\n"
        yield "event: end\ndata: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.get("/journal/chat")
async def chat(query: str):
    inputs = {
        "user": 1,
        "query": query
    }

    async def event_generator():
        async for item in journal_stream_chat_and_score(inputs):
            if item["type"] == "chat_token":
                yield f"event: token\ndata: {item['data']}\n\n"
        yield "event: end\ndata: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.post("/add-file/")
async def embed_file(file: UploadFile = File(...)):
    try:
        suffix = os.path.splitext(file.filename)[1].lower()
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name

        if suffix == ".txt":
            file_type, chunks_added = embed_file_to_vectorstore(tmp_path, "txt")
        elif suffix == ".pdf":
            file_type, chunks_added = embed_file_to_vectorstore(tmp_path, "pdf")
        else:
            raise HTTPException(status_code=400, detail="Unsupported file type")

        return {"status": "success", "file": file.filename, "chunks_added": chunks_added}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)