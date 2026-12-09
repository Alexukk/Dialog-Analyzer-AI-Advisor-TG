import ChatProcessor
import utils
import config
import Algorithm
start_date, end_date, context = utils.request_init_data()


Algorithm.parse_history(config.MESSAGES_FILE_PATH,start_date, end_date)
# ChatProcessor.main(config.MESSAGES_FILE_PATH, start_date, end_date, context)