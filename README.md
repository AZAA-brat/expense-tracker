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

## Limitations

- This bot is for one user only: because database is paired in the way that everybody can see anyone's expense 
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

## Project Structure

```
expense-tracker/
├── function/
│
```