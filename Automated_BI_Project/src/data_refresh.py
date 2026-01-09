import pandas as pd
from db_connection import get_connection

def refresh_data():
    conn = get_connection()
    query = "SELECT * FROM sales_data"
    df = pd.read_sql(query, conn)
    df.to_excel("reports/latest_sales.xlsx", index=False)
    print("Data refreshed successfully.")
