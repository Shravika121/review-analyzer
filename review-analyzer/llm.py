import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_review(text):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": f"Give a short sentiment (Positive/Negative) and summary of this review:\n{text}"}
            ],
            max_tokens=100
        )

        return response.choices[0].message.content

    except Exception as e:
        print("LLM error:", e)
        return "LLM Error"
