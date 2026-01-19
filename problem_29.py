
# Problem 29: Create a pandas DataFrame from a JSON string
import pandas as pd
import json
data = '{"Name":["Alice", "Bob", "Charlie"], "Age":[25, 30, 35]}'
df = pd.read_json(data)
print(df)
