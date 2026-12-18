"""Работа 2. Условные операторы, списки и циклы."""

# %% 1. Принадлежность числа интервалу
x = float(input("Введите x → "))
if x < -5:
    print("(-∞, -5)")
elif x <= 5:
    print("[-5, 5]")
else:
    print("(5, +∞)")

# %% 2. Проверка високосного года
year = int(input("Введите год → "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Високосный год")
else:
    print("Невисокосный год")

# %% 3. Повторяющиеся элементы в списке и множестве
values = [7, "abc", None, 2.5, [1, 2], {5, 5, 4, 3, 3}, True] * 2
print(values)
# Множество хранит только уникальные элементы и не сохраняет их порядок.

# %% 4. Замена последнего элемента с помощью pop и append
c_3 = [2, "a", [4, "stroka", 6.56], {5, 2, 3, 3, 4}]
c_3.pop()
c_3.append(True)
print(c_3)

# %% 5. Индексы, поиск, изменение элемента и длина списка
colors = ["синий", "белый", "зелёный"]
print(colors[0], colors[-1])
print(colors.index("белый"))
print("красный" in colors)
print("жёлтый" not in colors)
colors[1] = "красный"
print(colors)
print(len(colors))

# %% 6. Срезы и разворот элементов с чётными индексами
x = list(range(10))
print(x[1:6])
print(x[1:9:3])
print(x[::-1])
x[::2] = x[::2][::-1]
print(x)

# %% 7. Числа от 10 до 1 с шагом −3
number = 10
while number >= 1:
    print(number)
    number -= 3

# %% 8. Признаки человека
features = ["Возраст", "Рост", "Масса тела", "Цвет глаз", "Цвет волос"]
for feature in features:
    print(feature)

# %% 9. Список чисел от 2 до 15 включительно
numbers = list(range(2, 16))
print(numbers)

# %% 10. Числа от 105 до 5 с шагом −25
for number in range(105, 4, -25):
    print(number)

# %% 11. Шифр Цезаря для латинских букв
text = input("Введите фразу → ")
shift = int(input("Введите сдвиг → "))
result = ""
for char in text:
    if "A" <= char <= "Z":
        start = ord("A")
    elif "a" <= char <= "z":
        start = ord("a")
    else:
        result += char
        continue
    result += chr(start + (ord(char) - start + shift) % 26)
print(result)

# %% 12. Проверка палиндрома в цикле
text = input("Введите строку → ").lower()
left = 0
right = len(text) - 1
while left < right:
    if text[left] != text[right]:
        print("Не палиндром")
        break
    left += 1
    right -= 1
else:
    print("Палиндром")
