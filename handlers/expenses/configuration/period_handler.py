from aiogram import Router
from aiogram.types import CallbackQuery
from utils.callbacks import ExpenseListCB
from functions.period import period_range
from storage.expenses.list import list_expenses
from utils.phrases import EXPENSES_CHOICE, GENERICERROR, NO_EXPENSES
from keyboards.funcs.func_kbs import expense_list_kb
from utils.config import logger

router = Router()
@router.callback_query(ExpenseListCB.filter())
async def handle_configurational_choice(callback: CallbackQuery, callback_data: ExpenseListCB):
    await callback.answer()
    period = callback_data.period
    try:
        bounds = period_range(period)
    except ValueError:
        logger.error("Incorrect values")
        await callback.message.answer(GENERICERROR, parse_mode="HTML")
        return
    expenses = list_expenses(callback.from_user.id, bounds["start_utc"], bounds["end_utc"])
    if not expenses:
        await callback.message.answer(NO_EXPENSES, parse_mode="HTML")
        return
    await callback.message.answer(EXPENSES_CHOICE, parse_mode="HTML", reply_markup=expense_list_kb(expenses))