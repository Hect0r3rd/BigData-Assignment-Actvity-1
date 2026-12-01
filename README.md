# E-Commerce Transaction Analytics (Python, Pandas, SQLite)

Capstone project for the Revature Python SQL Data program. It cleans a raw e-commerce transaction dataset with Pandas, loads the result into a SQLite database, and answers business questions about sales, revenue, and customer spending with SQL.

![Final output](Final_Output.png)

## What it does

The pipeline in `lab.py` runs in four stages.

1. **Load and clean.** Transactions are read from `src/data/transactions.csv` into a Pandas DataFrame. Rows with missing values are dropped with `dropna`, and the `TransactionDate` column is converted to a `datetime` type.
2. **Create the database.** A SQLite connection is opened to `src/data/transactions.db` and a `transactions` table is defined.
3. **Insert the data.** The cleaned DataFrame is written to the `transactions` table with `to_sql`, replacing the table if it already exists, so each run starts fresh.
4. **Analyze with SQL.** Seven queries run against the stored data and the results are printed as a report.

## Questions answered

The queries cover the top 5 most sold products by transaction count, total revenue per month, how often each payment method is used, the top 5 cities by number of transactions, and the top 5 customers by total spend. They also compare sales of Hadoop-related and Spark-related products by matching product names, and find the top-spending customer in each city using a CTE with correlated subqueries, with ties broken by the lowest customer ID.

## Tech stack

Python, Pandas, SQLite (via the built-in `sqlite3` module), SQL.

## Running the project

You need Python 3 and Pandas (`pip install pandas`). SQLite support ships with Python.

```bash
git clone https://github.com/Hect0r3rd/E-Commerce-Transaction-Analytics.git
cd E-Commerce-Transaction-Analytics
python src/app.py
```

Run it from the repository root, because the data paths in `lab.py` are relative to it. The script expects the dataset at `src/data/transactions.csv` and writes the database to `src/data/transactions.db`. `app.py` is the entry point and calls `process_data()` from `lab.py`. The script prints each result set to the terminal, and a sample of the output is saved in `Final_Output.png`.
