import requests_handler
import utils
import config
import Algorithm


def process_chat_history(messages: list[Algorithm.Message], request_role, partial_request_role):
    text = ""
    for msg in messages:
        text += (f"[{msg.id}] {msg.name}: {msg.text} ({msg.time})"
                 f" {f"reaction {msg.reaction}" if msg.reaction != "none" else ''}\n")
    return text