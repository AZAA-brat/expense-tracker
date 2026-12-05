from aiogram.filters.callback_data import CallbackData

class CategoryCB(CallbackData, prefix="category"):
    category_id: int

class ReportsCB(CallbackData, prefix="period"):
    period:  str

class ChartsCB(CallbackData, prefix="chart"):
    kind: str

class PeriodCB(CallbackData, prefix="time"):
    kind: str
    period: str

class ExpenseListCB(CallbackData, prefix="explist"):
    period: str

class ExpenseCB(CallbackData, prefix="expense"):
    expense_id: int
    action: str