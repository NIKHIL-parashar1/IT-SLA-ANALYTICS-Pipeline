# Create a file named generate_data.py and run it, or run this in Jupyter Notebook
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Seed for reproducibility
np.random.seed(42)

num_rows = 1000

# Generating Ticket IDs
ticket_ids = [f"TIC-{1000 + i}" for i in range(num_rows)]

# Categories and Priorities
categories = ['Database', 'Network', 'Software', 'Hardware', 'Access Management']
priorities = ['P1', 'P2', 'P3', 'P4']
statuses = ['Resolved', 'Resolved', 'Resolved', 'In-Progress', 'Open'] # Higher weight to Resolved

# Generate random categories and priorities
ticket_cats = np.random.choice(categories, num_rows)
ticket_priorities = np.random.choice(priorities, num_rows, p=[0.1, 0.2, 0.4, 0.3]) # P1 is rare, P3/P4 common
ticket_statuses = np.random.choice(statuses, num_rows)

# Generate Dates
base_date = datetime(2026, 1, 1)
created_dates = [base_date + timedelta(days=int(np.random.randint(0, 90)), 
                                       hours=int(np.random.randint(0, 24)), 
                                       minutes=int(np.random.randint(0, 60))) for _ in range(num_rows)]

resolved_dates = []
for created, status in zip(created_dates, ticket_statuses):
    if status in ['Open', 'In-Progress']:
        resolved_dates.append(pd.NaT) # No resolution date for open tickets
    else:
        # P1 resolves faster, P4 takes time
        days_to_resolve = np.random.randint(0, 3)
        hours_to_resolve = np.random.randint(1, 24)
        resolved_time = created + timedelta(days=days_to_resolve, hours=hours_to_resolve)
        resolved_dates.append(resolved_time)

# SLA Target mapping based on Priority (In Hours)
# P1 = 4hrs, P2 = 12hrs, P3 = 24hrs, P4 = 48hrs
sla_map = {'P1': 4, 'P2': 12, 'P3': 24, 'P4': 48}
sla_targets = [sla_map[p] for p in ticket_priorities]

# Create DataFrame
df = pd.DataFrame({
    'Ticket_ID': ticket_ids,
    'Category': ticket_cats,
    'Priority': ticket_priorities,
    'Status': ticket_statuses,
    'Created_Date': created_dates,
    'Resolved_Date': resolved_dates,
    'SLA_Target_Hours': sla_targets
})

# Introduce some missing values intentionally in Category for cleaning practice
for _ in range(20):
    df.loc[np.random.randint(0, num_rows), 'Category'] = np.nan

# Save to CSV
df.to_csv('it_tickets_dataset.csv', index=False)
print("Dhan te nan! 'it_tickets_dataset.csv' successfully generate ho gayi hai tumhare folder mein.")