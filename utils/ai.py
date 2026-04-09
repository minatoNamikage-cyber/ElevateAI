import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage

load_dotenv()

client = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.7
)


# Generate Interview Question
def generate_question(role):

    prompt = f"""
    You are a technical interviewer.
    Ask one technical interview question for {role} developer.
    """

    response = client.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content


# Evaluate Answer
def evaluate_answer(question, answer):

    prompt = f"""
    Question: {question}

    Answer: {answer}

    Evaluate:
    - Score out of 10
    - Improvement suggestion
    """

    response = client.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content


# Generate Quiz
def generate_quiz(topic):

    prompt = f"""
    Generate 5 MCQ questions on {topic}
    Include:
    - Question
    - 4 options
    - Correct answer
    """

    response = client.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content

# Generate Quiz
def generate_quiz(topic):

    prompt = f"""
    Generate 5 MCQ questions on {topic}

    Format:
    Question:
    A)
    B)
    C)
    D)
    Answer:
    """

    response = client.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content