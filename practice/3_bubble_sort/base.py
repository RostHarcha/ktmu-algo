import random

random.seed(42)  # фиксированный seed — данные одинаковые у всех

BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA: dict[str, list[int]] = {
    "A_random": BASE,  # случайные
    "B_sorted": sorted(BASE),  # отсортированы по возрастанию
    "C_reverse": sorted(BASE, reverse=True),  # отсортированы по убыванию
    "D_nearly": [],  # почти отсортированные (см. ниже)
    "E_dups": [
        random.randint(0, 49) for _ in range(5000)
    ],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]
DATA["D_nearly"] = D
