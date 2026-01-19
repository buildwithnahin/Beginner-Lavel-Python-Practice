
# Problem 22: Create a pandas DataFrame and set a column as index
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
df.set_index('Name', inplace=True)
print(df)
