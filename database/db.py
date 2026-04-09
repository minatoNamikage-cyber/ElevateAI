from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)

db = client["prepgrid"]

users = db["users"]
questions = db["questions"]
interviews = db["interviews"]
quizzes = db["quizzes"]
payments = db["payments"]
bookmarks = db["bookmarks"]
submissions = db["submissions"]