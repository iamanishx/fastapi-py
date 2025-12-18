from fastapi import FastAPI
from google import genai
from io import StringIO
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

buffer = StringIO()


@app.get("/")
def ai(question: str):
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=f"use_query: {question} and history: {buffer.getvalue()}"
    )
    buffer.write(f"user_old_question: {question}")
    buffer.write("\n")
    buffer.write(f"ai_old_answer: {response.text}")
    buffer.write("\n")
    return response.text


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
