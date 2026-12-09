import requests_handler
import utils
import config
import Algorithm


def process_chat_history(messages: list[Algorithm.Message], ):
    text = ""
    i = 0
    j = 1
    for msg in messages:
        text += f"[{msg.id}] {msg.name}: {msg.text} ({msg.time}) {f"reaction {msg.reaction}" if msg.reaction != "none" else ''}\n"
        i += 1
        if i >= config.MESSAGES_PER_REQUEST or msg == messages[-1]:
            try:
                print("SENDING REQUEST №" + str(j) + "\n")
                ans = requests_handler.partial_request(text)
                utils.summary_buffer(ans)
                print("REQUEST №" + str(j) + " COMPLETED\n")
                j += 1
            except Exception as e:
                print(e)
                continue
            text = ""
            i = 0