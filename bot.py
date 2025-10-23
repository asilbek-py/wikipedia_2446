import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, StateFilter
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from config import BOT_TOKEN
from keyboards import til_tanlash_keybaord
from states import WikiStates
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.context import FSMContext
import wikipedia

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


@dp.message(CommandStart())
async def command_start_handler(message: Message, state: FSMContext):
    await message.answer(f"Salom, {message.from_user.full_name}! 😊") # type:ignore
    await message.answer("Wikipedia BOTga xush kelibsiz, tilni tanlang!", reply_markup=til_tanlash_keybaord)
    await state.set_state(WikiStates.til)


@dp.callback_query(StateFilter(WikiStates.til))
async def til_handler(call: CallbackQuery, state: FSMContext):
    tanlangan_til = call.data
    await state.update_data(til=tanlangan_til)
    # if tanlangan_til == 'uz':
    #     wikipedia.set_lang('uz') ....
    # elif tanlangan_til == 'ru':
    #     wikipedia.set_lang('ru') ...
    # elif tanlangan_til == 'en':
    #     wikipedia.set_lang('en') ... 
    wikipedia.set_lang(tanlangan_til)
    await call.message.answer("Til tanlandi, savolingizni yozing")
    await state.set_state(WikiStates.savol)


@dp.message(StateFilter(WikiStates.savol))
async def savol_handler(message: Message, state: FSMContext):
    user_savol = message.text
    data = await state.get_data()
    wikipedia.set_lang(data['til'])
    try:
        wiki_page = wikipedia.page(user_savol)
        summary = wikipedia.summary(user_savol, sentences=3)
        response = f"**{wiki_page.title}**\n\n{summary}\n\nFull article: {wiki_page.url}"
    except wikipedia.DisambiguationError as e:
        response = f"Bu mavzu bo'yicha bir nechta natijalar mavjud:\n" + "\n".join(e.options)
    except wikipedia.PageError:
        response = "Kechirasiz, bunday mavzu topilmadi."
    await message.answer(response, parse_mode='Markdown', reply_markup=ReplyKeyboardRemove())
    await state.clear()  # Clear state after answering
    await message.answer("Yana biror savol bormi? Boshlash uchun tilni tanlang!", reply_markup=til_tanlash_keybaord)
    await state.set_state(WikiStates.til)



async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
