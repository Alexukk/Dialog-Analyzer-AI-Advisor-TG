# GENERAL VALUES

MESSAGES_PER_REQUEST=100 # necessary to divide


# PROMPTS AND TEXTS

# MAIN TEST PROMPTS
ADDITIONAL_PROMPT="""Based on this chat history give me 10
                  ideas for next topics to discuss. my name is **Alexandrescu**"""

REQUEST_ROLE="""Ты опытный аналитик. Анализируй предоставленные данные и отвечай строго по задаче. 
                пиши коротко без разметки в формате удобного списка для мессенджера"""


# FULL SCAN PROMPTS
# this scenario features informative and big responses we need to get as many data as possible
# we need super full staffed output to be able to provide further discussion with AI about this chat.

FS_REQUEST_ROLE=""" You are a professional data analyst, analyze data an provide plain text 
response with the most important key concepts and data based on provided chat history Fit all the necessary and potentially important data
"""

FS_ADDITIONAL_PROMPT=""" Provide response in the plain but organised text. no extra data. only data resieved 
from analysis
"""""

# CONTEXT ADVISOR PROMPTS
# this scenario features answers based on data from FullChatScan.scan() and must return direct answer or advice
# based on provided context, this prompts and AI's own analysis
# should not be large. medium or small size output

CA_REQUEST_ROLE="""You are a professional data analyst, analyze data an provide plain text 
answer to user's context question based on provided chat data, do not make it large, lower-medium responce
"""

CA_ADDITIONAL_PROMPT=""" Provide response in the plain but organised text. no extra data.
"""""

# DATA SEARCH PROMPTS
# this scenario features enhanced data search based on formated data from the chat history
# AI should provide every mention of the data requested from context provided by the user

DS_REQUEST_ROLE="""You are a professional researcher / data analyst, analyze data an provide plain text 
answer to user's data requested in the context from user
"""

DS_ADDITIONAL_PROMPT=""" Provide response in the plain but organised text, every mention of the mentioned information. no extra data.
"""""


# PARTIAL CHAT SCAN PROMPTS
# Same as full chat scan just more accurate data extraction and answers

PS_REQUEST_ROLE="""You are a professional data analyst, analyze data an provide plain text 
answer to user's data requested in the context from user
"""

PS_ADDITIONAL_PROMPT=""" Provide response in the plain but organised text, every mention of the mentioned information. no extra data.
"""""

# FILE NAMES

BUFFER_FILE_PATH="./buffer/buffer.txt"
MESSAGES_FILE_PATH="messages/result.json"
CONTEXT_BUFFER_FILE_PATH="./buffer/full_scan_context.txt"
PARTIAL_SCAN_FILE_PATH="./buffer/partial_scan_result.txt"
# LOGGING CONFIG


ENHANCED_LOGGING=True