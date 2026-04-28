from openai import OpenAI
import os
from dotenv import load_dotenv
from prompt_builder import build_prompt

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_formula(user_input, language, category):

    prompt = build_prompt(user_input, category, language)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Sei un esperto Excel."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content