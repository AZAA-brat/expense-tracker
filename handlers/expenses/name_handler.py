from aiogram import F, types, Router
from aiogram.fsm.context import FSMContext
from utils.states import ExpenseState
from utils.phrases import AMOUNT_EXPENSE, EMPTY_INPUT_MESSAGE

router = Router()
@router.message(ExpenseState.entering_name, F.text)
async def save_expense_name(message: types.Message, state: FSMContext):
    name = message.text.strip()
    if not name:
        await message.answer(EMPTY_INPUT_MESSAGE, parse_mode="HTML")
        return
    await state.update_data(name=name)
    await state.set_state(ExpenseState.entering_amount)
    await message.answer(AMOUNT_EXPENSE, parse_mode="HTML")


