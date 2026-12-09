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


def parse_history(file_path, start_date, end_date):
    messages = []
    i = 0
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

        for item in data["messages"]: # USE reversed() to start from the end
            if not (start_date == end_date == "-"):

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
            if config.ENHANCED_LOGGING:
                print(msg) # Toggle in config.py
            i += 1

        return messages