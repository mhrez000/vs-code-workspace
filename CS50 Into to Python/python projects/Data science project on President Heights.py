import pandas as pd 
import numpy as np
data = pd.read_csv("python projects/president_heights.csv")
print(data.head())

height = np.array(data["height(cm)"])
print(height)

print("Mean of heights:", height.mean())
print("standard ecvation of heights:", height.std())
print("Minimum height:", height.min())
print("Maximum height:", height.max())
print("25th percentile =", np.percentile(height, 25))
print("median =",np.median(height))
print("75th percentile =", np.percentile(height, 75))

import matplotlib.pyplot as plt
import seaborn as sns
sns.set()

plt.hist(height)
plt.title("Height Distribution of US Presidents")
plt.xlabel("Height (cm)")
plt.ylabel("Number of Presidents")
plt.show()