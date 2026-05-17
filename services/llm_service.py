from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"),
base_url="https://openrouter.ai/api/v1")

def get_llm_response(user_query, model="gpt-4.1-mini"):
    try:

        response = client.chat.completions.create(
            model = model,
            messages = [{
                    "role": "system",
                    "content": "You are a Linux expert."
                },
                {
                    "role": "user",
                    "content": user_query
                }
            ],
            temperature=0.5,
            max_tokens=1000
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating LLM response: {e}")
        return f"Sorry, I encountered an error processing your request: {str(e)}"

