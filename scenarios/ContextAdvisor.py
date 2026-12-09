import config
import requests_handler
import utils


def ask(file_path, context):
    data = utils.context_load(file_path)
    if data is None:
      print("File reading failed for: [CONTEXT ADVISOR]")
    print("Data loaded for [CONTEXT ADVISOR]") if config.ENHANCED_LOGGING else None

    response = requests_handler.send_request(data, config.CA_ADDITIONAL_PROMPT, config.CA_REQUEST_ROLE, context)
    print(response) # change to a different output interface later.