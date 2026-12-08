from aiogram import F, Router, types
from aiogram.filters import Command
from utils.config import ADMIN_ID
from utils.phrases import ACCESS_GRANTED, ACCESS_NOT_GRANTED

router = Router()
not_admin = F.from_user.id != ADMIN_ID


@router.message(not_admin)
async def deny_message(message: types.Message):
    await message.answer(ACCESS_NOT_GRANTED, parse_mode="HTML")


@router.callback_query(not_admin)
async def deny_callback(callback: types.CallbackQuery):
    await callback.answer(ACCESS_NOT_GRANTED.replace("<i>", "").replace("</i>", ""), show_alert=True)


@router.message(Command("admin"))
async def grant_access(message: types.Message):
    await message.answer(ACCESS_GRANTED, parse_mode="HTML")
