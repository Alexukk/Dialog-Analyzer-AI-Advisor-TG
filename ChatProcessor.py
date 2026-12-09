import requests_handler
import utils
import config
import Algorithm
import MessageProcessor



def main(file_path, start_date, end_date, context):
    messages = Algorithm.parse_history(file_path, start_date, end_date)

    MessageProcessor.process_chat_history(messages)

    print("SUBMISSION SUCCESSFUL. MAIN REQUEST IS BEING SENT\n")
    result = requests_handler.send_request(utils.summary_reader(), config.ADDITIONAL_PROMPT, config.REQUEST_ROLE, context)

    with open(config.BUFFER_FILE_PATH, 'w+', encoding='utf-8') as file:
        file.write("")