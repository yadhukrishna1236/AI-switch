# AI Switch
A chat app where you can switch between different ai's in the middle of a
conversation without losing context.

![alt text](image-1.png)

## Features
- Chat with Groq or Gemini
- Switch models mid-conversation
- Conversation history saved in SQLite

## How it works
```mermaid
flowchart LR
    A[Web page] --> B[FastAPI /chat]
    B <--> C[(SQLite)]
    B <--> D[Provider adapters]
    D <--> E[Groq]
    D <--> F[Gemini]
```
The app stores the history itself and sends it to whichever model you pick.

## Tech stack
Python, FastAPI, SQLAlchemy,SQLite,HTML,CSS, JavaScript

## Run it locally
1. Clone the repo and open the folder.
2. `python -m venv venv`
3. `venv\Scripts\activate` (Linux/Mac: `source venv/bin/activate`)
4. `pip install -r requirements.txt`
5. Create a `.env` file:

       GROQ_API_KEY=your_key
       GEMINI_API_KEY=your_key

6. `uvicorn main:app --reload`
7. Open http://127.0.0.1:8000

## What I learned
- LLM APIs don't remember past messages, so my app saves the history in SQLite and sends it with every request.
- Groq and Gemini expect different message formats, so I wrote adapters that give them one common interface.
- While debugging with FastAPI, I learned what 404, 422 and 500 errors mean.

## Next steps
- Summarize long conversations
- Automatic fallback when a model fails
- Streaming replies