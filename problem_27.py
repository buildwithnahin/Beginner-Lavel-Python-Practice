
# Problem 27: Filter rows based on a condition and calculate mean
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
filtered_df = df[df['Age'] > 30]
mean_age = filtered_df['Age'].mean()
print(mean_age)
