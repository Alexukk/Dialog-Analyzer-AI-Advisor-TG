import Algorithm

def process_chat_history(messages: list[Algorithm.Message]):
    text = ""
    for msg in messages:
        text += (f"[{msg.id}] {msg.name}: {msg.text} ({msg.time})"
                 f" {f"reaction {msg.reaction}" if msg.reaction != "none" else ''}\n")
    return text