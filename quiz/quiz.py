from fastapi import APIRouter
from utils.ai import generate_quiz
from database.db import quizzes

router = APIRouter()


@router.post("/quiz/generate")
def generate(data: dict):

    topic = data["topic"]

    questions = generate_quiz(topic)

    quizzes.insert_one({
        "topic": topic,
        "questions": questions
    })

    return {
        "quiz": questions
    }