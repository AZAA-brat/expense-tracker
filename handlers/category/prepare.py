from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.callbacks import CategoryCB
from storage.categories.delete import delete_category
from storage.categories.count import count_category_expenses
from utils.phrases import SUCCESSFULLY_DELETED_CATEGORY, CATEGORY_ALREADY_DELETED, WARNING_CATEGORY_HAS_EXPENSES
from keyboards.inline import confirmation_kb
router = Router()
@router.callback_query(CategoryCB.filter(F.action == "delete"))
async def prepare_to_delete(callback: CallbackQuery, callback_data: CategoryCB):
    await callback.answer()
    category_id = callback_data.category_id
    count = count_category_expenses(callback.from_user.id, category_id)
    if count == 0:
        deleted = delete_category(callback.from_user.id, category_id)
        if deleted:
            await callback.message.answer(
                SUCCESSFULLY_DELETED_CATEGORY, parse_mode="HTML"
            )
        else:
            await callback.message.answer(CATEGORY_ALREADY_DELETED, parse_mode="HTML")
    else:
        await callback.message.answer(
            WARNING_CATEGORY_HAS_EXPENSES.format(count=count),
            reply_markup=confirmation_kb(category_id),
            parse_mode="HTML",
        )