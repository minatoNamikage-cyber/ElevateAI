from fastapi import APIRouter
from database.db import questions
from database.db import bookmarks, submissions

router = APIRouter()


# Add Question (Admin use)
@router.post("/practice/add")
def add_question(data: dict):

    questions.insert_one({
        "title": data["title"],
        "description": data["description"],
        "difficulty": data["difficulty"],
        "topic": data["topic"]
    })

    return {
        "message": "Question added"
    }


# Get All Questions
@router.get("/practice")
def get_questions():

    return list(questions.find({}, {"_id": 0}))


# Filter by difficulty
@router.get("/practice/difficulty/{level}")
def difficulty(level: str):

    return list(questions.find(
        {"difficulty": level},
        {"_id": 0}
    ))


# Filter by topic
@router.get("/practice/topic/{topic}")
def topic_filter(topic: str):

    return list(questions.find(
        {"topic": topic},
        {"_id": 0}
    ))

# Bookmark Question
@router.post("/practice/bookmark")
def bookmark(data: dict):

    bookmarks.insert_one({
        "user": data["user"],
        "question": data["question"]
    })

    return {"message": "Bookmarked"}


# Get Bookmarks
@router.get("/practice/bookmarks/{user}")
def get_bookmarks(user: str):

    return list(bookmarks.find(
        {"user": user},
        {"_id": 0}
    ))


# Mark Solved
@router.post("/practice/solve")
def solve(data: dict):

    submissions.insert_one({
        "user": data["user"],
        "question": data["question"],
        "status": "solved"
    })

    return {"message": "Marked solved"}


# Get Solved Questions
@router.get("/practice/solved/{user}")
def solved(user: str):

    return list(submissions.find(
        {"user": user},
        {"_id": 0}
    ))