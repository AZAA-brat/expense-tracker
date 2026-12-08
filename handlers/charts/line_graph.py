from aiogram.types import CallbackQuery, BufferedInputFile
from aiogram import Router
from utils.callbacks import PeriodCB
from utils.config import logger
from functions.charts.for_line import draw_line_chart
from functions.charts.for_pie import draw_pie_chart
from functions.period import period_range
from storage.reports.day import totals_by_day
from storage.reports.category import totals_by_category
from utils.phrases import GENERICERROR, NO_EXPENSES

router = Router()

@router.callback_query(PeriodCB.filter())
async def handle_period_chart(callback: CallbackQuery, callback_data: PeriodCB):
    await callback.answer()
    kind = callback_data.kind
    try:
        bounds = period_range(callback_data.period)
    except ValueError:
        logger.error("Incorrect values")
        await callback.message.answer(GENERICERROR, parse_mode="HTML")
        return
    start, end = bounds["start_utc"], bounds["end_utc"]
    if kind == "line":
        rows, draw, name = totals_by_day(callback.from_user.id, start, end), draw_line_chart, "line.png"
    elif kind == "pie":
        rows, draw, name = totals_by_category(callback.from_user.id, start, end), draw_pie_chart, "pie.png"
    else:
        logger.error("Unknown chart kind: kind=%r", kind)
        await callback.message.answer(GENERICERROR, parse_mode="HTML")
        return
    if not rows:
        await callback.message.answer(NO_EXPENSES, parse_mode="HTML")
        return
    await callback.message.answer_photo(BufferedInputFile(draw(rows), filename=name))
