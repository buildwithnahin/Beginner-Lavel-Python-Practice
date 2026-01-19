
# Problem 23: Create a random dataset and calculate correlation
import numpy as np
data = np.random.rand(100, 5)
corr = np.corrcoef(data, rowvar=False)
print(corr)
