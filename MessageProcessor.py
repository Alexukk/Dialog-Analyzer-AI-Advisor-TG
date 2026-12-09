import requests_handler
import utils
import config
import Algorithm


def process_chat_history(messages: list[Algorithm.Message], request_role, partial_request_role):
    text = ""
    i = 0
    j = 1
    for msg in messages:
        text += f"[{msg.id}] {msg.name}: {msg.text} ({msg.time}) {f"reaction {msg.reaction}" if msg.reaction != "none" else ''}\n"
        i += 1
        if i >= config.MESSAGES_PER_REQUEST or msg == messages[-1]:
            try:
                if config.ENHANCED_LOGGING:
                    print("SENDING REQUEST №" + str(j) + "\n")
                ans = requests_handler.partial_request(text, request_role, partial_request_role)
                utils.summary_buffer(ans)
                if config.ENHANCED_LOGGING:
                    print("REQUEST №" + str(j) + " COMPLETED\n")
                j += 1
            except Exception as e:
                print(e)
                continue
            text = ""
            i = 0