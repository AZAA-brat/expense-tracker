from utils.callbacks import CategoryCB
from utils.states import ExpenseState
from aiogram.types import CallbackQuery
from utils.phrases import ASK_EXPENSE
from aiogram.fsm.context import FSMContext
from aiogram import Router
router = Router()


@router.callback_query(CategoryCB.filter(), ExpenseState.choosing_category )
async def handle_expense(callback: CallbackQuery, callback_data: CategoryCB, state: FSMContext):
    await state.update_data(category_id=callback_data.category_id)
    await callback.answer()
    await state.set_state(ExpenseState.entering_name)
    await callback.message.answer(ASK_EXPENSE, parse_mode = "HTML")

