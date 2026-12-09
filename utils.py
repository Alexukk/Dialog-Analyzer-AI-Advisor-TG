import config

def request_init_data():
    date = input("Please enter date (type mm-dd): ")
    date2 = input("Please enter date (use - to skip): ")
    context = input("Please enter context (use - to skip): ")
    return date, date2, context


def context_save(file_name, data):
    try:
        with open(file_name, "w", encoding="utf-8") as summary:
            summary.write(str(data))

    except Exception as e:
        print(e)