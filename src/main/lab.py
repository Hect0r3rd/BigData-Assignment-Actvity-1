import pandas as pd
import sqlite3

def process_data():

    # Loading the transactions data from the CSV file into a pandas DataFrame
    file_path = r"src/data/transactions.csv" 
    df = pd.read_csv(file_path, encoding="utf-8")
    
    # Removing any rows with missing values in the DataFrame (Use dropna or another method)
    df.dropna(inplace=True)  # You can change this to other methods if required

    # Converting the 'TransactionDate' column to a datetime format using pandas
    df["TransactionDate"] = pd.to_datetime(df["TransactionDate"])

    # Setting up a connection to SQLite database and create a table if it doesn't exist
    conn = sqlite3.connect("src/data/transactions.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product TEXT,
        amount REAL,
        TransactionDate TEXT,
        PaymentMethod TEXT,
        City TEXT,
        Category TEXT
    )
    """)
    
    # TO DO: Insert data into the database
    # Your task: Insert the cleaned DataFrame into the SQLite database. Ensure to replace the table if it already exists.
    df.to_sql("transactions",conn, if_exists="replace", index=False)

    # Example Queries - Write SQL queries based on the instructions below

    # TO DO: Query for Top 5 Most Sold Products
    # Your task: Write an SQL query to find the top 5 most sold products based on transaction count.
    cursor.execute("""
    SELECT product,COUNT(customerid) as frequency FROM transactions
    GROUP BY product
    ORDER BY frequency DESC LIMIT 5
    """)
    top_products = cursor.fetchall()

    # TO DO:  Query for Monthly Revenue Trend
    # Your task: Write an SQL query to find the total revenue per month.
    cursor.execute("""
    SELECT strftime('%m',TransactionDate)as month, SUM(amount) as total FROM transactions
    GROUP BY month
    """)
    monthly_revenue = cursor.fetchall()

    # TO DO:  Query for Payment Method Popularity
    # Your task: Write an SQL query to find the popularity of each payment method used in transactions.
    cursor.execute("""
    SELECT PaymentMethod, COUNT(customerid) as frequency FROM transactions
    GROUP BY PaymentMethod
    """)
    payment_method_popularity = cursor.fetchall()


    # TO DO:  Query for Top 5 Cities with Most Transactions
    # Your task: Write an SQL query to find the top 5 cities with the most transactions.
    cursor.execute("""
    SELECT city, COUNT(customerid) as frequency FROM transactions
    GROUP BY city
    ORDER BY frequency DESC LIMIT 5
    """)
    top_cities = cursor.fetchall()



    # TO DO:  Query for Top 5 High-Spending Customers
    # Your task: Write an SQL query to find the top 5 customers who spent the most in total.
    cursor.execute("""
    SELECT customerid, SUM(amount) as total FROM transactions
    GROUP BY customerid
    ORDER BY total DESC LIMIT 5
    """)
    top_customers = cursor.fetchall()


    # TO DO:  Query for Hadoop vs Spark Related Product Sales
    # Your task: Write an SQL query to categorize products related to Hadoop and Spark and find their sales.
    cursor.execute("""
    SELECT product, SUM(amount) as total FROM transactions
    WHERE product LIKE '%Hadoop%' OR product LIKE '%Spark%'
    GROUP BY product
    """)
    hadoop_spark_sales = cursor.fetchall()



    # TO DO:  Query for Top Spending Customers in Each City
    # Your task: Write an SQL query to find the top spending customer in each city using subqueries.
    cursor.execute("""
    WITH totals AS (
        SELECT city, customerid, ROUND(SUM(amount),2) AS total_spent
        FROM transactions
        GROUP BY city, customerid
    )
    SELECT t.city, t.customerid, t.total_spent
    FROM totals t
    WHERE t.total_spent = (
        SELECT MAX(t2.total_spent)
        FROM totals t2
        WHERE t2.city = t.city
    )
      AND t.customerid = (
        SELECT MIN(t3.customerid)
        FROM totals t3
        WHERE t3.city = t.city
          AND t3.total_spent = (
              SELECT MAX(t4.total_spent)
              FROM totals t4
              WHERE t4.city = t.city
          )
    )
    ORDER BY t.city
    """)
    top_spending_customers = cursor.fetchall()

    print("Top 5 Most Sold Products:", top_products)
    print("\nMonthly Revenue Trend:", monthly_revenue)
    print("\nPayment Method Popularity:", payment_method_popularity)
    print("\nTop 5 Cities with Most Transactions:", top_cities)
    print("\nTop 5 High-Spending Customers:", top_customers)
    print("\nHadoop & Spark Sales:", hadoop_spark_sales)
    print("\nTop Spending Customers in Each City:", top_spending_customers)


    # Step 8: Close the connection
    # Your task: After all queries, make sure to commit any changes and close the connection
    conn.commit()
    conn.close()
    print("\n✅ Data Processing & Advanced Analysis Completed Successfully!")

if __name__ == "__main__":
    process_data()
