import numpy as np

# 1. Create a 1D array of numbers
scores = np.array([85, 92, 78, 95, 88])

# 2. Vectorized math (adds 5 to every score without a loop)
curved_scores = scores + 5

# 3. Basic statistics
average = np.mean(curved_scores)
highest = np.max(curved_scores)

# 4. Create a 2D array (matrix) and reshape it
matrix = np.arange(1, 7).reshape(2, 3)

print("Original scores:", scores)
print("Curved scores:  ", curved_scores)
print(f"Average: {average}, Highest: {highest}")
print("\n2x3 Matrix:\n", matrix)
