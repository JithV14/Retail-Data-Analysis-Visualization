import pandas as pd
import sqlite3 as sq3

def create_database_RetailDB():
    try:
        conn = sq3.connect('RetailDB.db')
        cursor = conn.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Customers (
            CustomerID INTEGER PRIMARY KEY,
            Country TEXT 
        )''')
        print("Table 'Customers' created.")

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            StockCode TEXT PRIMARY KEY,
            Description TEXT,
            UnitPrice REAL
        )''')
        print("Table 'Products' created.")

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Transactions (
            InvoiceNo TEXT PRIMARY KEY,
            CustomerID INTEGER,
            StockCode TEXT,
            Quantity INTEGER,
            InvoiceDate TEXT,
            UnitPrice REAL,
            TotalAmount_GBP REAL,
            FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
            FOREIGN KEY (StockCode) REFERENCES Products(StockCode)
        )''')
        print("Table 'Transactions' created.")

        conn.commit()
    except Exception as e:
        print(f"Error creating database: {e}")
    finally:
        conn.close()



def populate_tables():
    conn = sq3.connect('RetailDB.db')
    

    # Loading the CSV files into DataFrames
    customers_df = pd.read_csv('/Users/Admin/OneDrive/Documents/BIS IIT/BC/BC.CW/Online_Retail_II/customers.csv')
    products_df = pd.read_csv('/Users/Admin/OneDrive/Documents/BIS IIT/BC/BC.CW/Online_Retail_II/products.csv')
    transactions_df = pd.read_csv('/Users/Admin/OneDrive/Documents/BIS IIT/BC/BC.CW/Online_Retail_II/transactions.csv')

    # Handling missing or invalid data by dropping incomplete rows
    customers_df = customers_df.dropna()
    products_df = products_df.dropna()
    transactions_df = transactions_df.dropna()

    # Handling duplicate data and populating Customers table
    customers_df.to_sql('Customers', conn, if_exists='replace', index=False)

    # Handling duplicate data and populating Products table
    products_df.to_sql('Products', conn, if_exists='replace', index=False)

    # Handling duplicate data and populating Transactions table
    transactions_df.to_sql('Transactions', conn, if_exists='replace', index=False)

    
    conn.commit()
    conn.close()
    print("Data Populated")
