import base64
import os
import secrets
from fastapi import Request, Response

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Literal
from fastapi.responses import FileResponse

from db import (Conversation, add_message, create_conversation,
                get_messages, get_session)
from providers import ProviderError, get_provider

app = FastAPI()


@app.middleware("http")
async def require_password(request: Request, call_next):
    password = os.getenv("APP_PASSWORD")
    if password:
        expected = "Basic " + base64.b64encode(f"demo:{password}".encode()).decode()
        given = request.headers.get("authorization", "")
        if not secrets.compare_digest(given.encode(), expected.encode()):
            return Response("Login required", 401, {"WWW-Authenticate": "Basic"})
    return await call_next(request)

@app.get("/")
def home():
    return FileResponse("frontend/index.html")



class ChatRequest(BaseModel):
    message:str
    conversation_id:int | None=None
    provider:Literal["groq","gemini"]="groq"



class ChatResponse(BaseModel):
    conversation_id:int
    reply:str
    provider:str
    model:str


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, session: Session = Depends(get_session)):
    chat_id=request.conversation_id

    history=[]
    if chat_id is not None:
        if session.get(Conversation, chat_id) is None:
            raise HTTPException(404, "Conversation not found")
        history=get_messages(session, chat_id)
    history.append({"role": "user", "content": request.message})

    try:
        result = get_provider(request.provider).send(history)
    except ProviderError as e:
        raise HTTPException(502, str(e))

    if chat_id is None:
        chat_id=create_conversation(session)
    add_message(session, chat_id, "user", request.message)
    add_message(session, chat_id, "assistant", result["text"],
                result["provider"], result["model"])

    return ChatResponse(conversation_id=chat_id, reply=result["text"],
                        provider=result["provider"], model=result["model"])
