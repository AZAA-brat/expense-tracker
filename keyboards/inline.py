from aiogram.types import InlineKeyboardMarkup
from aiogram import types
from keyboards.callbacks import ReportsCB, ChartsCB
from utils.phrases import DAY, WEEK, MONTH, YEAR, PIE, CHART

reports_kb = InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text=DAY, callback_data=ReportsCB(period="day").pack()),
     types.InlineKeyboardButton(text=WEEK, callback_data=ReportsCB(period="week").pack())],
    [types.InlineKeyboardButton(text=MONTH, callback_data=ReportsCB(period="month").pack()),
    types.InlineKeyboardButton(text=YEAR, callback_data=ReportsCB(period="year").pack())]
]
)
charts_kb = InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text=PIE, callback_data=ChartsCB(kind="pie").pack()),
     types.InlineKeyboardButton(text=CHART, callback_data=ChartsCB(kind="line").pack())]
])