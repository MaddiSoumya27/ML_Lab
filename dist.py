import numpy as np
import scipy as sc
# dist=underroot (x2-x1)2+(y2-y1)2
x1=1
y1=1
x2=4
y2=5
# x1, y1 = map(float, input("Enter first point (x1 y1): ").split())
# x2, y2 = map(float, input("Enter second point (x2 y2): ").split())
dist=sc.spatial.distance.euclidean([x1, y1], [x2, y2])
print("Distance between points (1,1) and (4,5):", dist)