import requests_handler
import utils
import config
import Algorithm
import MessageProcessor

# LEGACY CODE | NO LONGER USED

def main(file_path, start_date, end_date, context):
    messages = Algorithm.parse_history(file_path, start_date, end_date)

    formated_data = MessageProcessor.process_chat_history(messages)

    print("SUBMISSION SUCCESSFUL. MAIN REQUEST IS BEING SENT\n") if formated_data else None
    result = requests_handler.send_request(formated_data, config.ADDITIONAL_PROMPT,
                                           config.REQUEST_ROLE, context)

    with open(config.BUFFER_FILE_PATH, 'w+', encoding='utf-8') as file:
        file.write("")