import pandas as pd
import sqlite3

# 1. CSV file load karo
df = pd.read_csv('it_tickets_dataset.csv')

# 2. Database se connect karo (Ye file apne aap ban jayegi)
conn = sqlite3.connect('it_company.db')

# 3. Data ko SQL table mein dalo
df.to_sql('tickets', conn, if_exists='replace', index=False)

print("Success! CSV data 'it_company.db' ke 'tickets' table mein save ho gaya hai.")
conn.close()