# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   Cookies = np.array(['Mon', 'Tues', 'Fri', 'Sat', 'Sun'])
   sold_boxes = np.array([4, 2, 3, 4, 7,])
   sample_graph = plt.plot(Cookies, sold_boxes)
   plt.show(sample_graph)

 
   plt.title("Cookies Sold")  # adding the graph title
   plt.xlabel("Days")  # adding the x label
   plt.ylabel("Number of Boxes")  # adding the y label






# arrays

# # 1D array
# a = np.array([1, 2])
# print("1D array:")
# print(a)

# # 2D array
# b = np.array([[1, 2], [3, 4]])
# print("2D array:")
# print(b)

# # 3D array
# c = np.array([[[1, 2], [3, 4]], [[5, 6]]])
# print("3D array:")
# print(c)

# #Mathematical Operations

# Aa = np.array([1, 3, 5])
# Bb = np.array([2, 4, 6])

# print(Aa + Bb)  # Addition
# print(Aa - Bb)  # Subtraction
# print(Aa * Bb)  # Multiplication
# print(Aa / Bb)  # Division

# Cc = np.array([[[1, 4], [3, 8]]])

# print(np.sum(Cc))  # Sum of all elements
# print(np.mean(Cc))  # Mean of all elements
# print(np.max(Cc))  # Maximum element
# print(np.min(Cc))  # Minimum element
