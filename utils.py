import config

def request_init_data():
    date = input("Please enter date (type mm-dd): ")
    date2 = input("Please enter date (use - to skip): ")
    context = input("Please enter context (use - to skip): ")
    return date, date2, context


def summary_buffer(data):
    try:
        with open(config.BUFFER_FILE_PATH, "a+", encoding="utf-8") as summary:
            summary.write("\n")
            summary.write(str(data))
            summary.flush()
    except  Exception as e:
        print(e)

def summary_reader():
    try:
        with open(config.BUFFER_FILE_PATH, "r", encoding="utf-8") as summary:
            data = summary.read()
            return data
    except Exception as e:
        print(e)
        return "Messages lost"

def context_save(file_name, data):
    try:
        with open(file_name, "w", encoding="utf-8") as summary:
            summary.write(str(data))

    except Exception as e:
        print(e)