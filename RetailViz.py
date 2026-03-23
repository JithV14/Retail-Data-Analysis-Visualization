import pandas as pd
import sqlite3 as sq3
import matplotlib.pyplot as plt
import seaborn as sns

#1.1 bar chart(with all data)
def plot_total_purchases_by_customer(data):
    plt.figure(figsize=(10, 6))
    plt.bar(data['CustomerID'], data['TotalPurchases'], color='orange')
    plt.title('Total Purchases by Each Customer')
    plt.xlabel('Customer ID')
    plt.ylabel('Total Purchases')
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


#1.2 line chart
def plot_monthly_revenue_trends(data):
    plt.figure(figsize=(12, 6))
    plt.plot(data['Month'], data['Revenue'], marker='o', color='green', linestyle='-', linewidth=2)
    plt.title('Monthly Revenue Trends')
    plt.xlabel('Month')
    plt.ylabel('Revenue')
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()


#1.3 horizontal bar chart
def plot_top_5_products_by_revenue(data):
    plt.figure(figsize=(10, 6))
    plt.barh(data['StockCode'], data['TotalRevenue'], color='red')
    plt.title('Top 5 Products by Revenue')
    plt.xlabel('Revenue')
    plt.ylabel('Stock Code')
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.show()


#1.4 pie chart
def plot_revenue_contribution_by_country(data):
    plt.figure(figsize=(10, 8))
    plt.pie(data['Revenue'], labels=data['Country'], autopct='%1.1f%%', startangle=120)
    plt.axis('equal')
    plt.title('Revenue Contribution by Country')
    plt.show()


# Fetching data
    customers_data = total_purchases_by_each_customer()  
    monthly_revenue = monthly_revenue_trends()  
    top_products = top_5_products_by_revenue()  
    country_revenue = revenue_contribution_by_country()  

    # Plotting the data
    plot_total_purchases_by_customer(customers_data)  
    plot_monthly_revenue_trends(monthly_revenue)  
    plot_top_5_products_by_revenue(top_products)  
    plot_revenue_contribution_by_country(country_revenue)