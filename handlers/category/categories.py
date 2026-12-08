from aiogram import types, Router, F
from utils.phrases import CATEGORIES
from functions.views.for_categories import show_category

router = Router()
@router.message(F.text == CATEGORIES)
async def show_categories_menu(message: types.Message):
    await show_category(message, message.from_user.id)

