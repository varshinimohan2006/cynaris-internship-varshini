import numpy as np
import pandas as pd

arr_1d = np.array([92, 87, 95, 88, 90])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print("1D:", arr_1d, "Shape:", arr_1d.shape)
print("2D Shape:", arr_2d.shape)
print("3D Shape:", arr_3d.shape)
print("Broadcasting:", arr_1d + 10)
print("Vectorised:", arr_1d * 2)

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print("Matrix Mul:\n", a @ b)

df = pd.DataFrame({'scores': [92, 87, 95, 88, 90], 'hours': [5, 4, 6, 4, 5]})
print("Mean:", df['scores'].mean())
print("Std:", df['scores'].std())
print("Correlation:\n", df.corr())