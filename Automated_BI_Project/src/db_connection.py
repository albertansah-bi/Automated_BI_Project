import os
import pandas as pd
from sqlalchemy import create_engine


import sqlalchemy

def get_connection():
    user = os.environ.get("DB_USER")
    password = os.environ.get("DB_PASS")
    server = "."
    db_name = "BI_DW"
    # -------------------------------
    # Use an f-string to inject the db_name parameter
    connection_url = (
        f"mssql+pyodbc://{user}:{password}@{server}/{db_name}?"
        "driver=ODBC+Driver+17+for+SQL+Server"
    )
    
    engine = sqlalchemy.create_engine(connection_url)
    return engine
