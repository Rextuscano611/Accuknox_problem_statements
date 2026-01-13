import pandas as pd
import sqlite3

df = pd.read_csv('3_data.csv')
conn = sqlite3.connect('my_database.db')
df.to_sql('users', conn, if_exists='append', index=False)
conn.close()

print("Data imported successfully")
