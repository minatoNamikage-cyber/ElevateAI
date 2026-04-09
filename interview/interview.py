from fastapi import APIRouter
from utils.ai import generate_question, evaluate_answer
from database.db import interviews

router = APIRouter()


@router.post("/interview/start")
def start(data: dict):

    role = data["role"]

    question = generate_question(role)

    return {"question": question}


@router.post("/interview/answer")
def answer(data: dict):

    question = data["question"]
    answer = data["answer"]

    result = evaluate_answer(question, answer)

    interviews.insert_one({
        "question": question,
        "answer": answer,
        "result": result
    })

    return {"result": result}