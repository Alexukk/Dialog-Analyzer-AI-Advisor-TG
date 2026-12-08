import json
from pydantic import BaseModel
import requests_handler
import utils
import config

class Message(BaseModel):
    name: str
    id: int
    time: str
    text: str
    reaction: str




def process_chat_history(file_path, start_date, end_date, context):
    messages = []
    i = 0
    with open(config.MESSAGES_FILE_PATH, 'r', encoding='utf-8') as file:
        data = json.load(file)

        for item in data["messages"]: # USE reversed() to start from the end
            if end_date == "-":
                if item["date"][5:10] != start_date:
                    continue
                if item["date"][5:10] < start_date: # THIS CONDITION SHOULD STAY < IF GOES FROM NEWEST TO OLDEST AND > IN OTHER CASES
                    break
            else:
                if not (start_date <= item["date"][5:10] <= end_date):
                    continue

                if item["date"][5:10] > end_date:
                    break

            if item["type"] != "message":
                continue

            try:
                msg = Message(
                    name=item["from"],
                    id=i,
                    time=item["date"],
                    text=str(item["text"]),
                    reaction="none"
                )
            except Exception as e:
                print(e)
                continue

            if item.get("reactions"):
                reaction = str(item["reactions"][0]["emoji"])
                msg.reaction = reaction
            try:
                messages.append(msg)
            except Exception as e:
                print(e)
                continue

            print(msg)
            i += 1

    print("\n")
    text = ""
    i = 0
    j = 1
    for msg in messages:
        text += f"[{msg.id}] {msg.name}: {msg.text} ({msg.time}) {f"reaction {msg.reaction}" if msg.reaction != "none" else ''}\n"
        i+=1
        if i >= config.MESSAGES_PER_REQUEST or msg == messages[-1]:
            try:
                print("SENDING REQUEST №" + str(j) + "\n")
                ans = requests_handler.partial_request(text)
                utils.summary_buffer(ans)
                print("REQUEST №" + str(j) + " COMPLETED\n")
                j+=1
            except Exception as e:
                print(e)
                continue
            text=""
            i=0

    print("SUBMISSION SUCCESSFUL. MAIN REQUEST IS BEING SENT\n")
    requests_handler.send_request(utils.summary_reader(), config.ADDITIONAL_PROMPT, context)

    with open(config.BUFFER_FILE_PATH, 'w+', encoding='utf-8') as file:
        file.write("")