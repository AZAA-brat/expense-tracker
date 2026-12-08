from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.callbacks import ExpenseCB
from storage.expenses.delete import delete_expense
from utils.phrases import ALREADY_DELETED, SUCCESSFULLY_DELETED, DELETE

router = Router()
@router.callback_query(ExpenseCB.filter(F.action == DELETE))
async def expense_deletor(callback: CallbackQuery, callback_data: ExpenseCB):
    await callback.answer()
    expense_id = callback_data.expense_id
    deleted_expense = delete_expense(callback.from_user.id, expense_id)
    if not deleted_expense:
        await callback.message.answer(ALREADY_DELETED, parse_mode="HTML")
        return
    await callback.message.answer(SUCCESSFULLY_DELETED, parse_mode="HTML")



