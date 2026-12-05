from aiogram import Router
from aiogram.types import CallbackQuery
from utils.callbacks import ChartsCB
from keyboards.funcs.func_kbs import period_keyboard
from utils.phrases import REPORTS_CHOICE

router = Router()
@router.callback_query(ChartsCB.filter())
async def send_period_keyboard(callback: CallbackQuery, callback_data: ChartsCB):
    await callback.answer()
    kind = callback_data.kind
    await callback.message.answer(REPORTS_CHOICE, parse_mode="HTML", reply_markup=period_keyboard(kind))