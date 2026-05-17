from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def stream_openai_response(user_query):
    print("In OpenAI")

    stream = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": user_query
            }
        ],
        stream=True,
        max_tokens=1000
    )

    for chunk in stream:

        if chunk.choices[0].delta.content:

            yield chunk.choices[0].delta.content