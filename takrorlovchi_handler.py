
from aiogram import Router, types

router = Router()

@router.message()
async def echo_handler(message: types.Message):
    if message.text:
        await message.answer(message.text)
