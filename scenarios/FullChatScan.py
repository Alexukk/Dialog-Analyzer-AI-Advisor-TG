import Algorithm
import MessageProcessor
import config
import requests_handler
import utils

def scan(file_path, context):
    # Scanning full file and parsing data
    messages = Algorithm.parse_history(file_path,"-", "-")
    # Processing messages and saving into buffer/buffer.txt
    MessageProcessor.process_chat_history(messages, config.FS_REQUEST_ROLE, config.FS_PARTIAL_REQUEST_ROLE)

    # Main request to AI to receive chat's summary

    try:
        with open(config.BUFFER_FILE_PATH, "w") as buffer:
            buffer.write("") # Clearing the data before the new context scan arrives
        answer = requests_handler.send_request(utils.summary_reader(),
                                      config.FS_REQUEST_ROLE, config.FS_REQUEST_ROLE, context)
        print("Full Scan response received, saving into the buffer.") if config.ENHANCED_LOGGING else None
        utils.context_save(config.CONTEXT_BUFFER_FILE_PATH, answer)
        print("Full response saved into a file.") if config.CONTEXT_BUFFER_FILE_PATH else None
    except Exception as e:
        print(e)

