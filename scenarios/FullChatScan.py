import Algorithm
import MessageProcessor
import config
import requests_handler
import utils

def scan(file_path, context):
    # Scanning full file and parsing data
    messages = Algorithm.parse_history(file_path,"-", "-")
    formated_data = MessageProcessor.process_chat_history(messages)

    # Main request to AI to receive chat's summary

    try:
        answer = requests_handler.send_request(formated_data,
                                      config.FS_ADDITIONAL_PROMPT, config.FS_REQUEST_ROLE, context)
        print("Full Scan response received, saving into the buffer.") if config.ENHANCED_LOGGING else None
        utils.context_save(config.CONTEXT_BUFFER_FILE_PATH, answer)
        print("Full response saved into a file.") if config.CONTEXT_BUFFER_FILE_PATH else None
        return answer
    except Exception as e:
        return e

