import os
from dotenv import load_dotenv
from google import genai
from io import StringIO

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))



def ai(question):
    buffer = StringIO()
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=f"use_query: {question} and history: {buffer.getvalue()}"
    )
    buffer.write(f"user_old_question: {question}")
    buffer.write("\n")
    buffer.write(f"ai_old_answer: {response.text}")
    buffer.write("\n")
    return response.text

if __name__ == "__main__":
    res=ai("who am i?")
    print(res)