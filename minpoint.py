import scipy.optimize as opt
import numpy as np
import matplotlib.pyplot as plt

f = lambda x: (x-3)**2

# Find minimum
res = opt.minimize_scalar(f)

print("Minimum point:", res.x)
print("Minimum value:", res.fun)

# Generate x and y values
x = np.arange(-2, 9, 1)
y = f(x)

# Plot graph
plt.plot(x, y, marker='o', label='f(x) = (x-3)^2')
plt.scatter(res.x, res.fun, color='red', label='Minimum point')

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Function Minimization")
plt.grid()
plt.legend()
plt.show()