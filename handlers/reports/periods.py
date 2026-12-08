from aiogram import Router
from aiogram.types import CallbackQuery
from utils.callbacks import ReportsCB
from storage.reports.day import totals_by_day
from storage.reports.total import total_by_period
from functions.period import period_range
from utils.config import logger

router = Router()
@router.callback_query(ReportsCB.filter())
async def handle_reports_choice(callback: CallbackQuery, callback_data: ReportsCB):
    await callback.answer()
    try:
        period = period_range(callback_data.period)
    except ValueError:
        logger.exception("Invalid reports period: period=%r", callback_data.period)
        return

    start_utc, end_utc = period["start_utc"], period["end_utc"]
    start_local, end_local = period["start_local"], period["end_local"]
    totals = total_by_period(callback.from_user.id, start_utc, end_utc)

    if totals["total_expense"] == 0 and totals["total_usd"] == 0:
        await callback.message.answer("No expenses in this period.")
        return

    day_rows = totals_by_day(callback.from_user.id, start_utc, end_utc)

    lines = [
        f"📅 {start_local} — {end_local}",
        "",
        f"Total UZS: {totals['total_expense']:,.0f} UZS",
        f"Total USD: ${totals['total_usd']:,.2f}",
        "",
    ]

    if day_rows:
        lines.append("By day:")
        for row in day_rows:
            lines.append(
                f"{row['day']}: "
                f"{row['total_expense']:,.0f} UZS, "
                f"${row['total_usd']:,.2f}"
            )
    else:
        lines.append("No daily expense rows found.")

    await callback.message.answer("\n".join(lines))

