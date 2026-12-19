def count_coins(path):
    with open(path, encoding="utf-8") as file:
        total = 0
        for line in file:
            if line.strip():
                total += int(line)
        return total


def demo():
    try:
        print(count_coins("coins.txt"))
    except FileNotFoundError:
        print("Файл не найден")
    except ValueError:
        print("В файле есть нечисловая строка")


# Опыт 1: обычный выход
file = open("coins.txt", encoding="utf-8")
with file:
    pass
print(file.closed)  # True

# Опыт 2: ошибка внутри with
file = open("coins.txt", encoding="utf-8")
try:
    with file:
        int("ой")
except ValueError:
    print("Перехвачено ValueError")
print(file.closed)  # True