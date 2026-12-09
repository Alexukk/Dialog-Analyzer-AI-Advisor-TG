from groq import Groq
from dotenv import load_dotenv
import os
import config

load_dotenv()


def send_request(data, prompt, role,contx):
    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": F"{role} \n CONTEXT FROM USER: {contx}",
            },
            {
                "role": "user",
                "content": f"{data}\n\n{prompt}"
            }
        ],
        max_tokens=8192,
        temperature=0.4,
    )

    result = chat_completion.choices[0].message.content
    print(result)
    return result


def partial_request(data, request_role, partial_request_role):
    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": request_role,
            },
            {
                "role": "user",
                "content": f"{data} {partial_request_role}",
            }
        ],
        max_tokens=8192,
        temperature=0.4,
    )
    return str(chat_completion.choices[0].message.content)