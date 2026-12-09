from groq import Groq
from dotenv import load_dotenv
import os
import config
from openrouter import OpenRouter

load_dotenv()


def send_request(data, prompt, role, contx):
    from openrouter import OpenRouter
    import os

    with OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY")) as client:
        response = client.responses.send(
            model="meta-llama/llama-3.3-70b-instruct",
            input=f"Role: {role} \n CONTEXT FROM USER: {contx}. Chat data: {data}. prompt: {prompt}",
        )

        if response.status != "completed":
            message = response.error.message if response.error else f"Response ended as {response.status}"
            raise RuntimeError(message)

        text = "".join(
            part.text
            for item in response.output if item.type == "message"
            for part in item.content if part.type == "output_text"
        )
        if not text:
            # A completed response can still carry no text. Handle it instead of showing a blank.
            raise RuntimeError(f"Empty reply (response {response.id})")
        print(text)
    return text