from dotenv import load_dotenv
load_dotenv()
from utils.config import bot, dp
from utils.logging_config import setup_logger
import logging
import asyncio
from storage.scheme.database import init_db
import handlers.start as start
import handlers.category.s_category as category
import handlers.category.categories as categories
import handlers.expenses.entry as entry
import handlers.expenses.category_handler as category_handler
import handlers.expenses.name_handler as name_handler
import handlers.expenses.amount_handler as amount_handler
import handlers.reports.periods as periods
import handlers.reports.entry_level as entry_level
import handlers.charts.charts_entry as charts_entry
import handlers.charts.kinds as kinds
import handlers.charts.line_graph as line_graph
init_db()
setup_logger()
dp.include_routers(start.router, category.router, categories.router, entry.router, category_handler.router, name_handler.router, amount_handler.router, entry_level.router, periods.router, charts_entry.router, kinds.router, line_graph.router)
logger = logging.getLogger(__name__)

async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())