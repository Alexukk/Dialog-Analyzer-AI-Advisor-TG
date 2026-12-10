from turtledemo.penrose import start

import config
import utils
from scenarios import FullChatScan
from scenarios import ContextAdvisor
from scenarios import DataSearch
from scenarios import PartialChatScan

option = int(input("Menu: \n"
            "1) Full Chat Scan\n"
            "2) ContextAdvisor\n"
            "3) DataSearch\n"
            "4) PartialChatScan\n"))

match int(option):
    case 1:
        FullChatScan.scan(config.MESSAGES_FILE_PATH, input("Enter scan context: "))
    case 2:
        ContextAdvisor.ask(config.CONTEXT_BUFFER_FILE_PATH, input("Enter advice question: "))
    case 3:
        print(DataSearch.start_search(config.MESSAGES_FILE_PATH, input("Enter search context: ")))
    case 4:
        start_date, end_date, contx = utils.request_init_data()
        print(PartialChatScan.scan(config.MESSAGES_FILE_PATH, start_date, end_date, contx))


#Algorithm.parse_history(config.MESSAGES_FILE_PATH,start_date, end_date)
#ChatProcessor.main(config.MESSAGES_FILE_PATH, start_date, end_date, context)