from utils.config import logger, SAMARKAND
from datetime import datetime
from storage.expenses.add import add_expense
from storage.categories.get_one import get_one_category
from functions.rate import get_cbu_rate
import sqlite3
import math
from aiogram.fsm.context import FSMContext
from aiogram import types, F, Router
from utils.states import ExpenseState
from utils.phrases import INVALID_NUMBER, EMPTY_INPUT_MESSAGE, TIMEOUT_ERROR, INTEGRITYERROR, CATEGORY_ALREADY_DELETED
router = Router()

@router.message(ExpenseState.entering_amount, F.text)
async def save_amount(message: types.Message, state: FSMContext):
    raw_amount = message.text.strip().replace(" ", "").replace(",", "")
    try:
        amount = float(raw_amount)
    except ValueError:
        await message.answer(INVALID_NUMBER, parse_mode="HTML")
        return
    if not math.isfinite(amount):
        await message.answer(INVALID_NUMBER, parse_mode="HTML")
        return
    if amount <= 0:
        await message.answer(EMPTY_INPUT_MESSAGE, parse_mode="HTML")
        return
    data = await state.get_data()
    category_id = data["category_id"]
    name = data["name"]
    date = datetime.now(SAMARKAND).date()
    category_name = get_one_category(message.from_user.id, category_id)
    try:
        rate = get_cbu_rate(date)
    except RuntimeError:
        logger.error("Error occurred while trying to get cbu rate", exc_info=True)
        await message.answer(TIMEOUT_ERROR, parse_mode="HTML")
        return
    try:
        expense_id = add_expense(message.from_user.id, category_id, amount, rate, name)
    except ValueError:
        await message.answer(INVALID_NUMBER, parse_mode="HTML")
        return
    except sqlite3.IntegrityError:
        logger.error("Couldn't save data to database", exc_info=True)
        await message.answer(INTEGRITYERROR, parse_mode="HTML")
        return
    if expense_id is None:
        await state.clear()
        await message.answer(CATEGORY_ALREADY_DELETED, parse_mode="HTML")
        return
    usd = amount / rate
    usd_amount = round(usd, 2)
    await state.clear()
    await message.answer(
        f"Expense saved!\n"
        f"Expense: {name}\n"
        f"Category: {category_name}\n"
        f"Amount: {amount} Soms\n"
        f"Amount in usd: {usd_amount} Dollars\n"
    )


