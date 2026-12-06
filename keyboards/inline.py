from aiogram.types import InlineKeyboardMarkup
from aiogram.enums import ButtonStyle
from aiogram import types
from utils.callbacks import ReportsCB, ChartsCB, ExpenseListCB, CategoryConfirmCB
from utils.phrases import DAY, WEEK, MONTH, YEAR, PIE, LINE, YES, NO

reports_kb = InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text=DAY, callback_data=ReportsCB(period="day").pack()),
     types.InlineKeyboardButton(text=WEEK, callback_data=ReportsCB(period="week").pack())],
    [types.InlineKeyboardButton(text=MONTH, callback_data=ReportsCB(period="month").pack()),
    types.InlineKeyboardButton(text=YEAR, callback_data=ReportsCB(period="year").pack())]
]
)
charts_kb = InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text=PIE, callback_data=ChartsCB(kind="pie").pack()),
     types.InlineKeyboardButton(text=LINE, callback_data=ChartsCB(kind="line").pack())]
])

expense_period_kb = InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text=DAY, callback_data=ExpenseListCB(period="day").pack()),
     types.InlineKeyboardButton(text=WEEK, callback_data=ExpenseListCB(period="week").pack())],
    [types.InlineKeyboardButton(text=MONTH, callback_data=ExpenseListCB(period="month").pack()),
    types.InlineKeyboardButton(text=YEAR, callback_data=ExpenseListCB(period="year").pack())]
]
)
def confirmation_kb(category_id):
    return InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text=YES, callback_data=CategoryConfirmCB(category_id=category_id, action="yes").pack(), style=ButtonStyle.SUCCESS),
         types.InlineKeyboardButton(text=NO, callback_data=CategoryConfirmCB(category_id=category_id, action="no").pack(), style=ButtonStyle.DANGER)]
    ])
