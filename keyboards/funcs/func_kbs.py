from aiogram.enums import ButtonStyle
from aiogram.types import InlineKeyboardMarkup
from aiogram import types
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.callbacks import PeriodCB, ExpenseCB
from utils.phrases import DAY, WEEK, MONTH, YEAR, DELETE, EDIT


def period_keyboard(kind):
    period_kb = InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text=DAY, callback_data=PeriodCB(kind=kind, period="day").pack()),
         types.InlineKeyboardButton(text=WEEK, callback_data=PeriodCB(kind=kind, period="week").pack())],
        [types.InlineKeyboardButton(text=MONTH, callback_data=PeriodCB(kind=kind, period="month").pack()),
        types.InlineKeyboardButton(text=YEAR, callback_data=PeriodCB(kind=kind, period="year").pack())]
    ]
    )
    return period_kb

def expense_list_kb(rows):
    builder = InlineKeyboardBuilder()
    for row in rows:
        builder.button(
            text=f"✏️ {row['e_name']}",
            callback_data=ExpenseCB(expense_id=row["e_id"], action=EDIT).pack(),
            style=ButtonStyle.PRIMARY,
        )
        builder.button(
            text=f"🗑 {row['e_name']}",
            callback_data=ExpenseCB(expense_id=row["e_id"], action=DELETE).pack(),
            style=ButtonStyle.DANGER,
        )
    builder.adjust(2)
    return builder.as_markup()