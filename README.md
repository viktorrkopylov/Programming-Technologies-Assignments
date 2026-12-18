# Programming Technologies Assignments

31 задание по курсу «Основы машинного обучения». Каждая работа оформлена как отдельный скрипт на Python.

| Работа | Что входит | Решения |
| --- | --- | --- |
| 01 · NumPy и pandas | 10 заданий. Матрицы, срезы таблиц, фильтрация, нормализация и стандартизация | [Python](solutions/01_numpy_pandas.py) |
| 02 · Основы Python | 12 заданий. Условия, списки, циклы, шифр Цезаря и палиндромы | [Python](solutions/02_python.py) |
| 03 · Классификация | 4 задания. Расстояния, кодирование категорий, k ближайших соседей и матрицы ошибок | [Python](solutions/03_classification.py) |
| 04 · Регрессия | 5 заданий. Экстраполяция, сравнение функций, простая и множественная регрессия, МНК для варианта 7 | [Python](solutions/04_regression.py) |

## Запуск

Для проверки использовался Python 3.12. Выполняйте команды из корня проекта.

**Linux и macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

После активации установите зависимости и запустите нужный файл.

```bash
python -m pip install -r requirements.txt
python solutions/01_numpy_pandas.py
python solutions/02_python.py
python solutions/03_classification.py
python solutions/04_regression.py
```

Во второй работе введите по очереди число, год, фразу, целый сдвиг и строку для проверки. Для проверки можно использовать следующие значения.

```text
5
2000
Abc XyZ, 123!
3
Шалаш
```

В работах 3 и 4 закройте окно графика, чтобы продолжить выполнение скрипта. В редакторах с поддержкой `# %%` задания можно запускать по блокам, начиная с импортов.

## Данные

- В работе 1 используется [Iris из коллекции akmand](https://raw.githubusercontent.com/akmand/datasets/master/iris.csv). Локальная копия находится в [data/iris.csv](data/iris.csv).
- В работе 3 для сравнения моделей используется [Iris из scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html). Для всех трёх значений k зафиксирована одна и та же тестовая выборка из 23 цветков.
- В прикладной задаче работы 3 использован набор [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/) под лицензией CC0. Авторы — Allison Horst, Alison Hill и Kristen Gorman. [Исходный CSV](https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv) · [Локальная копия](data/penguins.csv).
- В работе 4 данные для первых четырёх заданий составлены в учебных целях. Шесть пар значений в последнем задании взяты из варианта 7. Для них скрипт строит прямую и параболу методом наименьших квадратов и выводит таблицу расчётных значений.
