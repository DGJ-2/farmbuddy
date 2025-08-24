from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import json
from ai_agent.chatbot.chatbot import stream_chat_and_score
from ai_agent.vectordb.db_init import (search_journal_data, get_chat_context, search_general, get_last_n_interactions)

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
        "prev_chat": prev_chat
    }

    async def event_generator():
        async for item in stream_chat_and_score(inputs):
            if item["type"] == "chat_token":
                yield f"event: token\ndata: {item['data']}\n\n"
            elif item["type"] == "score":
                yield f"event: score\ndata: {json.dumps(item['data'])}\n\n"
        yield "event: end\ndata: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")