from ChatProcessor import process_chat_history
import utils
import config
start_date, end_date, context = utils.request_init_data()



process_chat_history(config.MESSAGES_FILE_PATH, start_date, end_date, context)