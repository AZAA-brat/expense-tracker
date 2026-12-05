from aiogram.types import InlineKeyboardMarkup
from aiogram import types
from utils.callbacks import ReportsCB, ChartsCB, PeriodCB
from utils.phrases import DAY, WEEK, MONTH, YEAR, PIE, LINE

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
def period_keyboard(kind):
    period_kb = InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text=DAY, callback_data=PeriodCB(kind=kind, period="day").pack()),
         types.InlineKeyboardButton(text=WEEK, callback_data=PeriodCB(kind=kind, period="week").pack())],
        [types.InlineKeyboardButton(text=MONTH, callback_data=PeriodCB(kind=kind, period="month").pack()),
        types.InlineKeyboardButton(text=YEAR, callback_data=PeriodCB(kind=kind, period="year").pack())]
    ]
    )
    return period_kb