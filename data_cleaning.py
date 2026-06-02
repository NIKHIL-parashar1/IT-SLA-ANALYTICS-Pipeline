import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Data Load karo
df = pd.read_csv('it_tickets_dataset.csv')

# 2. Data Cleaning
# Jo missing Categories hain, unhe 'Uncategorized' se bhar do
df['Category'] = df['Category'].fillna('Uncategorized')

# Dates ko proper format mein convert karo
df['Created_Date'] = pd.to_datetime(df['Created_Date'])
df['Resolved_Date'] = pd.to_datetime(df['Resolved_Date'])

# 3. Feature Engineering (Naye columns banana)
# Ticket solve hone mein kitne din lage?
df['Resolution_Time_Days'] = (df['Resolved_Date'] - df['Created_Date']).dt.total_seconds() / (24 * 3600)

# 4. Visualisation - Pattern Dekhna
plt.figure(figsize=(10, 6))

# Plot 1: Priority wise Ticket Count
sns.countplot(data=df, x='Priority', hue='Status', palette='viridis')
plt.title('Ticket Distribution by Priority and Status')
plt.savefig('priority_distribution.png') # Graph save kar lo
print("Graph 1: Priority Distribution saved as 'priority_distribution.png'")

# Plot 2: Category wise Resolution Time
plt.figure(figsize=(12, 6))
sns.barplot(data=df, x='Category', y='Resolution_Time_Days', estimator=sum)
plt.title('Total Resolution Time by Category')
plt.xticks(rotation=45)
plt.savefig('category_resolution.png')
print("Graph 2: Category Resolution saved as 'category_resolution.png'")

plt.show()