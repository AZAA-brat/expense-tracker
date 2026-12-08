import sqlite3
from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
import math
from utils.config import logger
from utils.phrases import INVALID_NUMBER, EMPTY_INPUT_MESSAGE, INTEGRITYERROR, ALREADY_DELETED
from utils.states import ExpenseState
from storage.expenses.update import update_expense

router = Router()
@router.message(ExpenseState.editing_amount, F.text)
async def save_edited_amount(message: types.Message, state: FSMContext):
    raw_amount = message.text.strip().replace(" ", "").replace(",", "").replace(".", "")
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
    expense_id = data["expense_id"]
    try:
        usd_amount = update_expense(user_id=message.from_user.id, new_expense=amount, expense_id=expense_id)
        if usd_amount is None:
            await message.answer(ALREADY_DELETED, parse_mode="HTML")
            return
    except ValueError:
        await message.answer(INVALID_NUMBER, parse_mode="HTML")
        return
    except sqlite3.IntegrityError:
        logger.error("Couldn't save data to database", exc_info=True)
        await message.answer(INTEGRITYERROR, parse_mode="HTML")
        return
    await state.clear()
    await message.answer(
        f"Expense changed successfully!\n"
        f"Amount: {amount} Soms\n"
        f"Amount in usd: {round(usd_amount, 2)} Dollars\n"
    )


