"""Работа 1. Массивы NumPy и таблицы pandas."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# %% 1.3.1. Шахматная доска 8 × 8
board = np.zeros((8, 8), dtype=int)
board[::2, 1::2] = 1
board[1::2, ::2] = 1
print(board)

# %% 1.3.2. Матрица 5 × 5 со значениями от 0 до 4 в каждой строке
matrix = np.tile(np.arange(5), (5, 1))
print(matrix)

# %% 1.3.3. Случайный массив 3 × 3 × 3
rng = np.random.default_rng(42)
cube = rng.integers(0, 10, size=(3, 3, 3))
print(cube)

# %% 1.3.4. Единицы на границе и нули внутри
frame = np.ones((5, 5), dtype=int)
frame[1:-1, 1:-1] = 0
print(frame)

# %% 1.3.5. Сортировка по убыванию
numbers = np.array([3, 8, 1, 4, 9, 2])
print(np.sort(numbers)[::-1])

# %% 1.3.6. Форма, размер и размерность матрицы
matrix = np.arange(12).reshape(3, 4)
print(matrix)
print("Форма", matrix.shape)
print("Число элементов", matrix.size)
print("Размерность", matrix.ndim)

# %% 2.3.1. Евклидово расстояние между двумя Series
a = pd.Series([1, 2, 3])
b = pd.Series([4, 6, 3])
distance = ((a - b) ** 2).sum() ** 0.5
print(distance)

# %% 2.3.2. Загрузка CSV в DataFrame
url = "https://raw.githubusercontent.com/akmand/datasets/master/iris.csv"
path = Path(__file__).resolve().parents[1] / "data" / "iris.csv"
iris = pd.read_csv(path if path.exists() else url)
print(iris.shape)

# %% 2.3.3. Статистика, срез строк и отбор по условию
print(iris.head(2).to_string())
print(iris.tail(3).to_string())
print(iris.describe().round(2))
print(iris.iloc[1:4].to_string())
virginica = iris.loc[iris["species"] == "virginica"]
print(virginica.head(2).to_string())

# %% 3.3.2. Минимаксное преобразование длины и стандартизация ширины
scaled = iris.copy()
length = "sepal_length_cm"
width = "sepal_width_cm"
scaled[[length]] = MinMaxScaler().fit_transform(iris[[length]])
scaled[[width]] = StandardScaler().fit_transform(iris[[width]])
print(scaled[[length, width]].head().round(4))
print("Диапазон длины", scaled[length].min(), scaled[length].max())
print("Среднее ширины", f"{scaled[width].mean():z.4f}")
print("Стандартное отклонение ширины", round(scaled[width].std(ddof=0), 4))
