import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#load csv file
df=pd.read_csv("financial_transactions.csv")
print("Dataset:")
print(df)

#basic data analysis
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

#calculate average of selected column
avg_amount=df["Amount"].mean()
print("\nAverage Transaction Amount:",avg_amount)

#bar chart(transaction type vs amount)
plt.bar(df['TransactionType'],df['Amount'])
plt.xlabel("Transaction Type")
plt.ylabel("Amount")
plt.title("Transaction Amount by Type")
plt.show()

#scatter plot(account balance)vs amount
plt.scatter(df['AccountBalance'],df['Amount'])
plt.xlabel("AccountBalance")
plt.ylabel("Transaction Amount")
plt.title("Account Balance vs Transaction Amount")
plt.show()

#heatmap (correlation)
correlation=df[['Amount','AccountBalance','Fraud']].corr()
sns.heatmap(correlation,annot=True,cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()