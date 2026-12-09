import ChatProcessor
import utils
import config
start_date, end_date, context = utils.request_init_data()



ChatProcessor.main(config.MESSAGES_FILE_PATH, start_date, end_date, context)