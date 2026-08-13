from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

app.mount("/static", StaticFiles(directory="."), name="static")


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def read_root():
    return FileResponse("index.html")


@app.post("/ask")
def ask_question(payload: QuestionRequest):
    return {"answer": f"Backend received: {payload.question}"}