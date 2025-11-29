from fastapi import FastAPI
from src.api.request_schema import RequestSchema
from src.rag.pipeline import get_answer
from src.api.response_format import response_success
from dotenv import load_dotenv


load_dotenv()

app = FastAPI()

@app.get("/")
def hello():
    return "hello world"


@app.post("/ask")
async def ask_question(payload: RequestSchema):
    answer = await get_answer(**payload.model_dump())
    return response_success(answer)