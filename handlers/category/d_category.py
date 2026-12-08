from aiogram import Router, F
from aiogram.types import CallbackQuery
from functions.views.for_categories import show_category
from storage.categories.delete import delete_category
from utils.callbacks import CategoryConfirmCB
from utils.phrases import SUCCESSFULLY_DELETED_CATEGORY, CATEGORY_ALREADY_DELETED

router = Router()
@router.callback_query(CategoryConfirmCB.filter(F.action == "yes"))
async def confirm_delete(callback: CallbackQuery, callback_data: CategoryConfirmCB):
    await callback.answer()
    deleted = delete_category(callback.from_user.id, callback_data.category_id)

    if deleted:
        await callback.message.edit_text(
            SUCCESSFULLY_DELETED_CATEGORY, parse_mode="HTML"
        )
        await show_category(callback.message, callback.from_user.id)
    else:
        await callback.message.edit_text(CATEGORY_ALREADY_DELETED, parse_mode="HTML")
