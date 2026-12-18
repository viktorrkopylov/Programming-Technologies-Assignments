"""Работа 4. Регрессия и метод наименьших квадратов."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# %% 1. Экстраполяция полиномами первой, второй и третьей степени
x = np.arange(1, 9)
y = np.array([3.2, 4.1, 5.3, 6.0, 7.4, 9.5, 12.6, 16.9])
grid = np.linspace(1, 10, 200)
plt.figure(figsize=(7, 3.6))
plt.scatter(x, y, color="black", label="Данные")
for degree in (1, 2, 3):
    A = np.vander(x, degree + 1)
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    p = np.poly1d(coef)
    print(f"P{degree}  {coef.round(4)}  P{degree}(10) = {p(10):.3f}")
    plt.plot(grid, p(grid), label=f"Степень {degree}")
plt.axvspan(8, 10, color="grey", alpha=0.12, label="Экстраполяция")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(alpha=0.2)
plt.show()

# %% 2. Сравнение пяти функций по средней квадратичной ошибке
x = np.arange(1, 11)
y = np.array([2.1, 3.3, 4.1, 4.9, 5.4, 5.7, 6.1, 6.3, 6.6, 6.8])
functions = {
    "Линейная": lambda x, a, b: a + b * x,
    "Квадратичная": lambda x, a, b, c: a + b * x + c * x**2,
    "Логарифмическая": lambda x, a, b: a + b * np.log(x),
    "Степенная": lambda x, a, b: a * x**b,
    "Экспоненциальная": lambda x, a, b, c: a + b * np.exp(-c * x**2)
}
grid = np.linspace(1, 10, 200)
plt.figure(figsize=(8, 4))
plt.scatter(x, y, color="black", label="Данные", zorder=3)
for name, f in functions.items():
    start = [7, -5, 0.1] if name == "Экспоненциальная" else None
    coef, _ = curve_fit(f, x, y, p0=start)
    mse = np.mean((y - f(x, *coef)) ** 2)
    print(f"{name:18} {coef.round(4)}  MSE = {mse:.5f}")
    plt.plot(grid, f(grid, *coef), label=name)
plt.xlabel("x")
plt.ylabel("y")
plt.grid(alpha=0.2)
plt.legend()
plt.show()

# %% 3. Линейная регрессия для стажа и зарплаты
salary = pd.DataFrame({
    "Стаж": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Зарплата": [48, 57, 63, 72, 81, 85, 94, 103, 107, 118]
})
X = salary[["Стаж"]]
y = salary["Зарплата"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression().fit(X_train, y_train)
print(f"y = {model.intercept_:.3f} + {model.coef_[0]:.3f}x")
pred = model.predict(X_test)
print(X_test.assign(Факт=y_test, Прогноз=pred.round(2)))
new = pd.DataFrame({"Стаж": [6.5]})
print(f"Прогноз при стаже 6,5 года {model.predict(new)[0]:.2f} тыс. руб.")

plt.figure(figsize=(6, 3.4))
plt.scatter(X_train["Стаж"], y_train, label="Обучение")
plt.scatter(X_test["Стаж"], y_test, label="Тест")
plt.plot(X["Стаж"], model.predict(X), color="teal", label="Регрессия")
plt.xlabel("Стаж, лет")
plt.ylabel("Зарплата, тыс. руб.")
plt.legend()
plt.show()

# %% 4. Множественная регрессия для стоимости аренды
flats = pd.DataFrame({
    "Площадь": [31, 35, 40, 42, 48, 50, 55, 62, 65, 70, 72, 80],
    "До метро": [12, 5, 18, 7, 10, 4, 15, 8, 20, 6, 14, 10],
    "Аренда": [30, 38, 34, 41, 44, 49, 45, 54, 50, 62, 57, 66]
})
X = flats[["Площадь", "До метро"]]
y = flats["Аренда"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
model = LinearRegression().fit(X_train, y_train)
a, b = model.coef_
print(f"y = {model.intercept_:.3f} {a:+.3f}x1 {b:+.3f}x2")
pred = model.predict(X_test)
print(X_test.assign(Факт=y_test, Прогноз=pred.round(2)))
new = pd.DataFrame({"Площадь": [52], "До метро": [10]})
print(f"Прогноз аренды {model.predict(new)[0]:.2f} тыс. руб. в месяц")

# %% 5. Метод наименьших квадратов. Вариант 7
x = np.array([1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
y = np.array([2, 6, 4, 4, 2, 5])
table = pd.DataFrame({"x": x, "y": y})
grid = np.linspace(1, 2, 200)
plt.figure(figsize=(7, 3.6))
plt.scatter(x, y, color="black", label="Эксперимент", zorder=3)
for degree in (1, 2):
    A = np.vander(x, degree + 1)
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    p = np.poly1d(coef)
    table[f"P{degree}(x)"] = p(x)
    mse = np.mean((y - p(x)) ** 2)
    print(f"P{degree}  {coef.round(6)}  MSE = {mse:.5f}")
    plt.plot(grid, p(grid), label=f"Степень {degree}")
print(table.round(4).to_string(index=False))
plt.xlabel("x")
plt.ylabel("y")
plt.grid(alpha=0.2)
plt.legend(ncol=3, loc="upper center")
plt.ylim(1.5, 7.2)
plt.show()
