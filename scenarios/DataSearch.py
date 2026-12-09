import MessageProcessor
import config
import requests_handler
import Algorithm


def start_search(file_path, context):
    data = MessageProcessor.process_chat_history(Algorithm.parse_history(file_path, "-", "-"))

    print("MESSAGES PROCESSED SUCCESSFULLY FOR: [DataSearch]") if data else None

    response = requests_handler.send_request(data, config.DS_ADDITIONAL_PROMPT,
                                            config.DS_ADDITIONAL_PROMPT, context)
    return response