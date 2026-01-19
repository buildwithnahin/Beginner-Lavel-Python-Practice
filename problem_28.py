
# Problem 28: Generate a histogram with multiple bins
import matplotlib.pyplot as plt
import numpy as np
data = np.random.randn(1000)
plt.hist(data, bins=50)
plt.title('Histogram with 50 bins')
plt.show()
