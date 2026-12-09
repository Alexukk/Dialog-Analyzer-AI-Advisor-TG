import config
import os

def request_init_data():
    date = input("Please enter initial date (type mm-dd): ")
    date2 = input("Please enter end date (use - to skip): ")
    context = input("Please enter context for more accuracy (use - to skip): ")
    return date, date2, context


def context_save(file_name, data):
    try:
        with open(file_name, "w", encoding="utf-8") as summary:
            summary.write(str(data))

    except Exception as e:
        print(e)

def context_load(file_name):
    if not os.path.exists(file_name):
        return "Context file does not exist. run 'Full scan' first, then repeat your request."
    try:
        with open(file_name, "r", encoding="utf-8") as summary:
            return summary.read()
    except Exception as e:
        print(e)
        return f"An error occurred while reading the context file: {e}"