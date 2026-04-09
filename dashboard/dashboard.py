from fastapi import APIRouter
from database.db import interviews, quizzes, submissions

router = APIRouter()


@router.get("/dashboard/{user}")
def dashboard(user: str):

    interview_count = interviews.count_documents({
        "user": user
    })

    quiz_count = quizzes.count_documents({
        "user": user
    })

    solved_count = submissions.count_documents({
        "user": user
    })

    return {
        "interviews_attempted": interview_count,
        "quiz_attempted": quiz_count,
        "questions_solved": solved_count
    }