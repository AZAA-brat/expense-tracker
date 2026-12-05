from aiogram import F, Router, types
from utils.phrases import EXPENSES, REPORTS_CHOICE
from keyboards.inline import expense_period_kb

router = Router()
@router.message(F.text == EXPENSES)
async def show_expense_periods(message: types.Message):
    await message.answer(REPORTS_CHOICE, parse_mode="HTML", reply_markup=expense_period_kb)