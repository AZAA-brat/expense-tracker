## Project Structure

- A telegram bot for creating categories and save expenses to them
- The interface is English by default

## Features

- **Categories/Add category:** You can create categories, save expenses to them, also you can only delete the category, if category contains expense it will ask before deleting if its empty it deletes it straightforward
- **Expenses/Add expense:** You can add expenses to whichever category you want, you can edit or delete the expense by triggering EXPENSES button
- **Reports:** Four periods: day, week, month & year: press whichever you want and it will send how much you spent throughout that period
- **Charts:** Two choices: Pie and Line graph, four periods as well: press whichever you want and, it will send either Pie or line graph
- **Pie:** Overview by categories
- **Line graph:** Overview by period
- **UZS-USD from actual CBU rate:** Bot uses real rate from CBU(Central Bank of Uzbekistan)
- **Colourful Inline Buttons:** Deletion or editing expense/category will have colourful inline buttons
- **Bold and Italian fonts:** Almost every text is in html code and turned into bold or italian font 
## Limitations

- You can only enter the expense amount in UZS 

## Tech Stack

- Python 3.10+
- [aiogram 3.14](https://docs.aiogram.dev/) for the Telegram bot framework and colourful inline buttons
- [python-dotenv](https://pypi.org/project/python-dotenv/) for loading the `.env` file
- [requests](https://github.com/psf/requests) to get CBU rate
- [matplotlib](https://github.com/matplotlib/matplotlib) for sending interactive pie charts and line graphs
- [sqlite3] database where all the data is stored
- [Bytesio] keeps the data in an in-memory bytes buffer.
- [pillow] (https://github.com/python-pillow/Pillow) to send the image

## Screenshots
**Main page:**

![Main page](Screenshots/main.page.png)

**Categories:**

![Categories](Screenshots/Categories.png)

**Expenses:**

![Expenses](Screenshots/Expenses.png)

**Adding expense:**

![Adding expense](Screenshots/Add_expense.png)

**Adding category:**

![Adding category](Screenshots/Add_category.png)

**Reports:**

![Reports](Screenshots/Reports.png)

**Charts:**

![Charts](Screenshots/Charts.png)

## Project Structure

```
expense-tracker/
├── Deploy/                            # For deployment
│   ├── Dockerfile.py                  # For railway to deploy
│   └── Dockerfile.dockerignore.py     # Ignores private credentials
├── function/                          # Folder of all functions for handlers
│   ├── charts/                        # Subfolder for creating charts
│   │   ├── for_line.py                # Creates .png for line graphs
│   │   └── for_pie.py                 # Creates .png for pie charts
│   ├── views/                         # Subfolder which sends kb_builder
│   │   ├── for_categories.py          # Shows categories as inline_kb
│   │   └── for_expenses.py            # Categories for creating expense
│   ├── period.py                      # Function which gets current time
│   └── rate.py                        # Gets current CBU rate
├── handlers/                          # Folder of all handlers
│   ├── category/                      # Subfolder for categories flow
│   │   ├── abort.py                   # Cancels deletion of category
│   │   ├── categories.py              # Shows all categories
│   │   ├── d_category.py              # Deletes category
│   │   ├── prepare.py                 # Entry for deleting category
│   │   └── s_category.py              # Adds categories
│   ├── charts/                        # Subfolder which handles charts 
│   │   ├── charts_entry.py            # Sends choice_kb for charts
│   │   ├── kinds.py                   # Sends period_kb for both of charts
│   │   └── line_graph.py              # Sends line or pie chart
│   ├── expenses/                      # Subfolder of expenses flow
│   │   ├── configuration              # Subsubfolder of editing and deleting
│   │   │   ├── deletor.py             # deletes expense
│   │   │   ├── editor.py              # edits expense
│   │   │   ├── expense_period.py      # four period choices
│   │   │   ├── finish.py              # finished edit or deleting
│   │   │   └── period_handler.py      # handler which handles periods
│   │   ├── amount_handler.py          # saves amount of expense
│   │   ├── category_handler.py        # saves category where expense goes
│   │   ├── entry.py                   # entry point where expenses added
│   │   └── name_handler.py            # saves name of the expense
│   ├── reports/                       # Subfolder which deals with reports
│   │   ├── entry_level.py             # Sends period_kb 
│   │   └── periods.py                 # Handles period_kb and sends report
│   ├── admin.py                       # Handler where everything begins
│   └── start.py                       # Handler which triggers if I am admin
├── keyboards/                         # Folder which stores keyboards
│   ├── funcs/                         # Subfolder which stores builders
│   │   └── func_kbs.py                # Kb_builders
│   ├── inline.py                      # Inline keyboards
│   └── reply.py                       # Reply keyboard
├── Screenshots/                       # Folder where images for readme live
├── storage/                           # Whole database
│   ├── categories/                    # Categories table flow
│   │   ├── add.py                     # Adds category
│   │   ├── count.py                   # Counts all categories
│   │   ├── delete.py                  # Deletes one category
│   │   ├── get.py                     # Gets all categories
│   │   ├── get_one.py                 # Gets one category
│   │   └── list.py                    # Lists all categories
│   ├── expenses/                      # Expenses table flow
│   │   ├── add.py                     # Adds expense
│   │   ├── delete.py                  # Deletes expense
│   │   ├── get.py                     # Gets all expenses
│   │   ├── list.py                    # Lists all expenses
│   │   └── update.py                  # Updates expense
│   ├── reports/                       # Subfolder for reports
│   │   ├── category.py                # Pie chart (by category)
│   │   ├── day.py                     # Gets daily expense logs
│   │   └── total.py                   # Gets all expense logs
│   ├── scheme/                        # Subfolder of db and pragma key
│   │   ├── connection.py              # Pragma key, used in all db funcs
│   │   └── database.py                # File which creates db
│   ├── users/                         # Subfolder of users flow
│   │   ├── get.py                     # Gets username
│   │   ├── get_or_create.py           # Gets or creates user
│   │   └── update.py                  # Updates user 
├── utils/                             # Folder of reusable components
│   ├── callbacks.py                   # Callback classes for inline_kb
│   ├── config.py                      # Bot, dp, logger and utc live there
│   ├── logging_config.py              # Function which logs everything 
│   ├── phrases.py                     # Phrases for tg bot
│   └── states.py                      # FSM states 
├── .env.example                       # How .env variable should look like
├── .gitignore                         # You know what this for
├── bot.py                             # Main file which starts the bot
├── README.md                          # Project description
└── requirements.txt                   # All requirements
```

## Setup

**1. Prerequisites:** Python 3.10 or newer, and aiogram 3.14 for colourful buttons

**2. Clone the Repository:**
``` shell
git clone https://github.com/AZAA-brat/expense-tracker
cd expense-tracker
```
**3. Install Dependencies:**
```
pip install -r requirements.txt
```
**4. Create a `.env` file in the project root:** 
`.env` token variables are in `.env.example`

**5. Get your tokens:**
`BOT_TOKEN:` Get it from ([@BotFather](https://t.me/BotFather))
`ADMIN_ID:` Get if from [@userinfobot](https://t.me/userinfobot)

## Notes

- Never commit `.env` and `tracker.db`, It Is excluded by `.gitignore`

## Deployment

This bot is deployed on railway and If you want to deploy this bot too, follow these rules:

On Railway:
1. Create a new project from your GitHub repo. (Pushing these files means a commit, which I haven't made.)
2. Under Variables, add:
   - RAILWAY_DOCKERFILE_PATH = Deploy/Dockerfile
   - BOT_TOKEN = your token
   - ADMIN_ID = your Telegram user_id (only this user can use the bot)
3. Add a volume with mount path /data. Without it, the database is wiped on every redeploy or restart.
4. Keep it to one replica. Two copies of the bot polling Telegram at once cause conflict errors.