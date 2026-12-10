import Algorithm
import MessageProcessor
import config
import requests_handler
import utils

def scan(file_path,start_date, end_date ,context):
    # Scanning full file and parsing data
    messages = Algorithm.parse_history(file_path,start_date, end_date)
    formated_data = MessageProcessor.process_chat_history(messages)

    # Main request to AI to receive chat's summary

    try:
        with open(config.PARTIAL_SCAN_FILE_PATH, "w") as buffer:
            buffer.write("")

        answer = requests_handler.send_request(formated_data,
                                      config.PS_ADDITIONAL_PROMPT, config.PS_REQUEST_ROLE, context)
        print("Partial Scan response received, saving into the buffer.") if config.ENHANCED_LOGGING else None
        utils.context_save(config.PARTIAL_SCAN_FILE_PATH, answer)
        print("Partial response saved into a file.") if config.CONTEXT_BUFFER_FILE_PATH else None
        return answer
    except Exception as e:
        print(e)

