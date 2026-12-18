from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
import Dictionary


main_menu_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text=Dictionary.ANALYSIS_OPTIONS_BTN), KeyboardButton(text=Dictionary.USAGE_GUIDE_BTN)],
    [KeyboardButton(text=Dictionary.UPLOAD_HISTORY_BTN)]
], one_time_keyboard=True, input_field_placeholder="Choose your option")



analysis_menu_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text=Dictionary.FULL_SCAN_BTN), KeyboardButton(text=Dictionary.PERIODIC_SCAN_BTN)],
    [KeyboardButton(text=Dictionary.CONTEXT_ADVISOR_BTN), KeyboardButton(text=Dictionary.DATA_SEARCH_BTN)],
    [KeyboardButton(text=Dictionary.MAIN_MENU_BTN)],
])