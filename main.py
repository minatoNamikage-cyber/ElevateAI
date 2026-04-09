from fastapi import FastAPI
from auth.auth import router as auth_router
from interview.interview import router as interview_router
from quiz.quiz import router as quiz_router
from practice.practice import router as practice_router
from practice.code_runner import router as code_router
from dashboard.dashboard import router as dashboard_router


app = FastAPI()

app.include_router(auth_router)

app.include_router(interview_router)

app.include_router(quiz_router)

app.include_router(practice_router)

app.include_router(code_router)

app.include_router(dashboard_router)


@app.get("/")
def home():
    return {"message": "PrepGrid Running"}