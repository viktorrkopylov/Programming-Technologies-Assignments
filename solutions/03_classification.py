"""Работа 3. Расстояния и классификация методом ближайших соседей."""

from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder

# %% 1. Расстояния между четырьмя точками в пространстве
points = np.array([[0, 0, 0], [1, 4, 2], [4, 1, 3], [3, 3, 2]])
names = "ABCD"
weights = np.array([1, 2, 1])
rows = []
for i, j in combinations(range(4), 2):
    d = points[i] - points[j]
    rows.append([names[i] + names[j], np.linalg.norm(d), d @ d,
                 np.sqrt(weights @ (d ** 2)), np.abs(d).sum(),
                 np.count_nonzero(d), np.abs(d).max()])

columns = ["Пара", "Евклид", "Квадрат", "Взвеш.", "L1", "Хэмминг", "Чебышёв"]
print(pd.DataFrame(rows, columns=columns).round(3).to_string(index=False))

ax = plt.figure(figsize=(5, 4)).add_subplot(projection="3d")
ax.view_init(elev=25, azim=35)
ax.scatter(*points.T, s=55, color="teal", depthshade=False)
for name, (x, y, z) in zip(names, points):
    ax.text(x, y, z + 0.18, name)
ax.set(xlabel="x", ylabel="y", zlim=(0, 3.5))
ax.set_zlabel("z", labelpad=-2)
plt.show()

# %% 2. Сравнение k = 1, 5 и 10 на ирисах Фишера
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.15, random_state=42,
    stratify=iris.target
)
fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharex=True, sharey=True)
for ax, k in zip(axes, [1, 5, 10]):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    score = accuracy_score(y_test, pred)
    print(f"k = {k}, верно {(pred == y_test).sum()}/{len(y_test)} ({score:.2%})")
    print(confusion_matrix(y_test, pred))

    for i, name in enumerate(iris.target_names):
        group = X_test[y_test == i]
        ax.scatter(group[:, 2], group[:, 3], label=name)
    errors = X_test[pred != y_test]
    ax.scatter(errors[:, 2], errors[:, 3], s=120, facecolors="none",
               edgecolors="red", linewidths=2, label="Ошибка")
    ax.set_title(f"k = {k}  ·  {score:.2%}")
    ax.set_xlabel("Длина лепестка, см")
    ax.grid(alpha=0.2)
axes[0].set_ylabel("Ширина лепестка, см")
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=4)
fig.tight_layout(rect=(0, 0.12, 1, 1))
plt.show()

# %% 3. Подготовка данных о людях
people = pd.DataFrame({
    "Возраст": [20, 25, 30, 40, 25],
    "Рост": [170, 180, np.nan, 160, 180],
    "Город": ["Казань", "Омск", "Казань", "Москва", "Омск"]
})
people = people.drop_duplicates()
people["Рост"] = people["Рост"].fillna(people["Рост"].median())
numeric = ["Возраст", "Рост"]
people[numeric] = MinMaxScaler().fit_transform(people[numeric])
people = pd.get_dummies(people, columns=["Город"], dtype=int)
print(people.to_string(index=False))

# %% 4. Определение вида пингвина по измерениям, острову и полу
path = Path(__file__).resolve().parents[1] / "data" / "penguins.csv"
data = pd.read_csv(path).dropna()
numeric = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
categories = ["island", "sex"]
X = data[numeric + categories]
y = data["species"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
preprocess = ColumnTransformer([
    ("numbers", MinMaxScaler(), numeric),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories)
])
model = make_pipeline(preprocess, KNeighborsClassifier(n_neighbors=5))
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(f"Точность {accuracy_score(y_test, pred):.2%}")
labels = model.classes_
cm = confusion_matrix(y_test, pred, labels=labels)
print(pd.DataFrame(cm, index=labels, columns=labels))
