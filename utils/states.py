from aiogram.fsm.state import StatesGroup, State

class CategoryState(StatesGroup):
    category = State()

class ExpenseState(StatesGroup):
    choosing_category = State()
    entering_name = State()
    entering_amount = State()
    editing_amount = State()