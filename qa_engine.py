import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def answer_question(
        question,
        context):

    prompt = f"""
Context:

{context}

Question:

{question}

Answer only using the context.
If the answer is not present,
say so.
"""

    response = model.generate_content(
        prompt
    )

    return response.text