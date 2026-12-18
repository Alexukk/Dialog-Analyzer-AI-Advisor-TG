import asyncio
from aiogram import Bot, Dispatcher, F, types, Router
import os
import dotenv
from aiogram.filters import CommandStart
import Dictionary
import Keyboards as keyboards
dotenv.load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_KEY")
bot = Bot(token=str(TOKEN))

dp = Dispatcher()

router = Router()
@router.message(CommandStart())
async def send_welcome(message: types.Message):
    await message.answer(Dictionary.WELCOME_TEXT, reply_markup=keyboards.main_menu_kb, parse_mode="HTML")


@router.message(F.text == Dictionary.ANALYSIS_OPTIONS_BTN)
async def usage_guide(message: types.Message):
    await message.answer(Dictionary.ANALYSIS_PREVIEW_TEXT, reply_markup=keyboards.analysis_menu_kb, parse_mode="HTML")

@router.message(F.text == Dictionary.MAIN_MENU_BTN)
async def main_menu(message: types.Message):
    await message.answer(Dictionary.MAIN_MENU_RETURN_TEXT, reply_markup=keyboards.main_menu_kb, parse_mode="HTML")

@router.message(F.text == Dictionary.USAGE_GUIDE_BTN)
async def usage_guide(message: types.Message):
    await message.answer(Dictionary.USAGE_GUIDE_TEXT, reply_markup=keyboards.main_menu_kb, parse_mode="HTML")



async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        print("Starting bot...")
        asyncio.run(main())
    except Exception as e:
        print(e)