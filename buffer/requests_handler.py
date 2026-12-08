from groq import Groq
from dotenv import load_dotenv
import os
import config

load_dotenv()



def check_availability():
    pass


def send_request(data, prompt, contx):
    check_availability()

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": F"{config.REQUEST_ROLE} \n CONTEXT FROM USER: {contx}",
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


def partial_request(data):
    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": config.REQUEST_ROLE,
            },
            {
                "role": "user",
                "content": f"{data} {config.PARTIAL_REQUEST_SPECIFICATIONS}",
            }
        ],
        max_tokens=8192,
        temperature=0.4,
    )
    return str(chat_completion.choices[0].message.content)