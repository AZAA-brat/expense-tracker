from aiogram.fsm.context import FSMContext
from aiogram import types, F, Router
from functions.views.for_expenses import show_category_for_expenses
from utils.states import ExpenseState
from utils.phrases import ADD_EXPENSE
router = Router()
@router.message(F.text == ADD_EXPENSE)
async def category_handler(message: types.Message, state: FSMContext):
    await state.set_state(ExpenseState.choosing_category)
    await show_category_for_expenses(message)

