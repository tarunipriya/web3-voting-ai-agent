from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.agent import ask_agent

app = FastAPI()

# Allow frontend (React) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ask")
async def ask(query: dict):
    response = ask_agent(query["mode"], query["message"])
    return {"response": response}
