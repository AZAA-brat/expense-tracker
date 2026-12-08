from storage.categories.list import list_categories
from aiogram.types import Message
from keyboards.funcs.func_kbs import categories_list_kb
from utils.phrases import NO_CATEGORIES, CATEGORY_LIST

async def show_category(message: Message, user_id: int) -> None:
    categories = list_categories(user_id)
    if not categories:
        await message.answer(NO_CATEGORIES)
        return
    await message.answer(
        CATEGORY_LIST,
        reply_markup=categories_list_kb(categories),
    )