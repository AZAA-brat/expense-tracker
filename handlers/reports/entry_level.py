from aiogram import F, Router, types
from utils.phrases import SHOW_REPORT, REPORTS_CHOICE
from keyboards.inline import reports_kb

router = Router()
@router.message(F.text == SHOW_REPORT)
async def handle_pick(message: types.Message):
    await message.answer(REPORTS_CHOICE, parse_mode="HTML", reply_markup=reports_kb)
