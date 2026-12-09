import requests_handler
import utils
import config
import Algorithm
import MessageProcessor



def main(file_path, start_date, end_date, context):
    messages = Algorithm.parse_history(file_path, start_date, end_date)
    print("\n")

    MessageProcessor.process_chat_history(messages)

    print("SUBMISSION SUCCESSFUL. MAIN REQUEST IS BEING SENT\n")
    requests_handler.send_request(utils.summary_reader(), config.ADDITIONAL_PROMPT, context)

    with open(config.BUFFER_FILE_PATH, 'w+', encoding='utf-8') as file:
        file.write("")