import matplotlib.pyplot as plt
import numpy as np

xpoint=np.array([1,2,3,4,5])
ypoint=np.array([1,50,100,150,200])

plt.barh(xpoint,ypoint, ms=10, color="red",)
plt.title("Graph")
plt.xlabel("line 1")
plt.ylabel("line 2")
plt.grid()
plt.legend(loc="upper left")
plt.show()