import ChatProcessor
import utils
import config
import Algorithm
from scenarios import FullChatScan
from scenarios import ContextAdvisor

option = int(input("Menu: \n"
            "1) Full Chat Scan\n"
            "2) ContextAdvisor\n"))

match int(option):
    case 1:
        FullChatScan.scan(config.MESSAGES_FILE_PATH, input("Enter scan context: "))
    case 2:
        ContextAdvisor.ask(config.CONTEXT_BUFFER_FILE_PATH, input("Enter advice question: "))


#Algorithm.parse_history(config.MESSAGES_FILE_PATH,start_date, end_date)
#ChatProcessor.main(config.MESSAGES_FILE_PATH, start_date, end_date, context)