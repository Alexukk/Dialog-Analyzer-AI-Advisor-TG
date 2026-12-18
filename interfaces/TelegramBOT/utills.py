import os
import config

def file_check(file_path):
    if os.path.exists(file_path):
        return True # continue
    else:
        return False # message.answer(Dictionary.HISTORY_NOT_FOUND_TEXT)


def save_history(file):
    try:
        with open(config.MESSAGES_FILE_PATH, "w") as f:
            f.write(str(file))
        print("[TELEGRAM]: File saved successfully")

    except Exception as e:
        print(e)