from utils.callbacks import CategoryConfirmCB
from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.phrases import CANCELLED_DELETE

router = Router()
@router.callback_query(CategoryConfirmCB.filter(F.action == "no"))
async def cancel_delete(callback: CallbackQuery):
    await callback.answer("Cancelled")
    await callback.messxage.edit_text(CANCELLED_DELETE, parse_mode="HTML")