
# Problem 8: Merge two DataFrames with a common column
import pandas as pd
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Alice', 'Bob', 'Charlie']})
df2 = pd.DataFrame({'ID': [1, 2, 3], 'Age': [25, 30, 35]})
merged_df = pd.merge(df1, df2, on='ID')
print(merged_df)
