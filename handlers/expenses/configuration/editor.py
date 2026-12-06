from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from utils.callbacks import ExpenseCB
from utils.states import ExpenseState
from utils.phrases import EDITING_AMOUNT, EDIT
router = Router()

@router.callback_query(ExpenseCB.filter(F.action == EDIT))
async def edit_expense(callback: CallbackQuery, callback_data: ExpenseCB, state: FSMContext):
    await state.update_data(expense_id=callback_data.expense_id)
    await callback.answer()
    await state.set_state(ExpenseState.editing_amount)
    await callback.message.answer(EDITING_AMOUNT, parse_mode="HTML")
