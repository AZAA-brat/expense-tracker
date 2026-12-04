from aiogram import Router, F, types
from utils.phrases import CHARTS, CHARTS_CHOICE
from keyboards.inline import charts_kb

router = Router()
@router.message(F.text == CHARTS)
async def charts_handler(message: types.Message):
    await message.answer(CHARTS_CHOICE, parse_mode="HTML", reply_markup=charts_kb)