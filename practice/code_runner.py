import requests
from fastapi import APIRouter

router = APIRouter()

API_URL = "https://ce.judge0.com/submissions"


@router.post("/run-code")
def run_code(data: dict):

    source_code = data["code"]
    language_id = data["language_id"]

    payload = {
        "source_code": source_code,
        "language_id": language_id,
        "stdin": ""
    }

    response = requests.post(
        API_URL + "?base64_encoded=false&wait=true",
        json=payload
    )

    return response.json()