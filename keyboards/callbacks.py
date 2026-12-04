from aiogram.filters.callback_data import CallbackData

class CategoryCB(CallbackData, prefix="category"):
    category_id: int

class ReportsCB(CallbackData, prefix="period"):
    period:  str

class ChartsCB(CallbackData, prefix="kind"):
    kind: str