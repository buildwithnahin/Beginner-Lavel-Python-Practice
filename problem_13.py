
# Problem 13: Create a pandas DataFrame and sort it by a column
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
sorted_df = df.sort_values('Age')
print(sorted_df)
