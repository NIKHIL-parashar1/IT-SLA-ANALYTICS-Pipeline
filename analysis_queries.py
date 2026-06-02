import sqlite3
import pandas as pd

conn = sqlite3.connect('it_company.db')

# Query 1: Har category mein kitne tickets hain? (Volume Analysis)
query1 = """
SELECT Category, COUNT(*) as Total_Tickets
FROM tickets
GROUP BY Category
ORDER BY Total_Tickets DESC;
"""

# Query 2: SLA Breach Analysis (Sabse important query)
# Hum check karenge ki kitne tickets 'SLA_Target_Hours' se late resolve hue
query2 = """
SELECT 
    Ticket_ID, 
    Priority, 
    Category,
    SLA_Target_Hours,
    (strftime('%s', Resolved_Date) - strftime('%s', Created_Date)) / 3600.0 AS Hours_Taken,
    CASE 
        WHEN ((strftime('%s', Resolved_Date) - strftime('%s', Created_Date)) / 3600.0) > SLA_Target_Hours 
        THEN 'BREACHED' 
        ELSE 'MET' 
    END AS SLA_Status
FROM tickets
WHERE Status = 'Resolved';
"""

# Result ko print karke dekhte hain
print("--- Category-wise Ticket Volume ---")
print(pd.read_sql(query1, conn))

print("\n--- SLA Performance (First 10 rows) ---")
analysis_df = pd.read_sql(query2, conn)
print(analysis_df.head(10))

conn.close()