import config
from scenarios import FullChatScan
from scenarios import ContextAdvisor
from scenarios import DataSearch
from scenarios import PartialChatScan

def output(data):
    print(data)


def request_init_data():
    date = input("Please enter initial date (type mm-dd): ")
    date2 = input("Please enter end date (use - to skip): ")
    context = input("Please enter context for more accuracy (use - to skip): ")
    return date, date2, context


def menu():
    option = 1
    while option != 0:
        option = int(input("Menu: \n"
                           "1) Full Chat Scan\n"
                           "2) ContextAdvisor\n"
                           "3) DataSearch\n"
                           "4) PartialChatScan\n"
                           "0) Quit\n"))

        match int(option):
            case 1:
                output(FullChatScan.scan(config.MESSAGES_FILE_PATH, input("Enter scan context: ")))
            case 2:
                output(ContextAdvisor.ask(config.CONTEXT_BUFFER_FILE_PATH, input("Enter advice question: ")))
            case 3:
                output(DataSearch.start_search(config.MESSAGES_FILE_PATH, input("Enter search context: ")))
            case 4:
                start_date, end_date, contx = request_init_data()
                output(PartialChatScan.scan(config.MESSAGES_FILE_PATH, start_date, end_date, contx))

    print("Program ended")