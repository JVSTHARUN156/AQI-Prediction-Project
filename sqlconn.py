import sqlite3
import pandas as pd
conn = sqlite3.connect(r"E:\Capstone_regression\regression.db")  
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
for table in tables:
    print(table[0])
conn.close()