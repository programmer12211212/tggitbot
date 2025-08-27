
from aiogram import Router, types
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        text=f"Salom, {message.from_user.first_name}! Botimizga xush kelibsiz!"
    )
