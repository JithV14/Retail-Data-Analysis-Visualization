import sqlite3 as sq3
import pandas as pd

#1.1 
def total_purchases_by_each_customer():
    conn = sq3.connect('RetailDB.db')
    query = """
    SELECT CustomerID, SUM(Quantity) AS TotalPurchases
    FROM Transactions
    GROUP BY CustomerID
    ORDER BY TotalPurchases DESC;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


#1.2
def monthly_revenue_trends():
    conn = sq3.connect('RetailDB.db')
    query = """
    SELECT strftime('%Y-%m', InvoiceDate) AS Month, SUM(TotalAmount_GBP) AS Revenue
    FROM Transactions
    GROUP BY Month
    ORDER BY Month ASC;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


#1.3
def top_5_products_by_revenue():
    conn = sq3.connect('RetailDB.db')
    query = """
    SELECT StockCode, SUM(TotalAmount_GBP) AS TotalRevenue
    FROM Transactions
    GROUP BY StockCode
    ORDER BY TotalRevenue DESC
    LIMIT 5;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


#1.4 
def revenue_contribution_by_country():
    conn = sq3.connect('RetailDB.db')
    query = """
    SELECT c.Country, SUM(t.TotalAmount_GBP) AS Revenue
    FROM Transactions t
    JOIN Customers c on t.CustomerID = c.CustomerID
    GROUP BY c.Country
    ORDER BY Revenue DESC;
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

if __name__ == "__main__":
    print("Total Purchases by Each Customer:")
    print(total_purchases_by_each_customer())

    print("Monthly Revenue Trends:")
    print(monthly_revenue_trends())

    print("Top 5 Products by Revenue:")
    print(top_5_products_by_revenue())

    print("Revenue Contribution by Country:")
    print(revenue_contribution_by_country())
