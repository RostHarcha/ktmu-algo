from tests import SortResult, test_sorts
from collections import defaultdict


def bubble_sort(a: list[int]) -> SortResult:
    """
    Базовая пузырьковая сортировка
    """
    res = a[:]
    n = len(a)
    cmp_count = 0
    swap_count = 0
    for i in range(n):
        for j in range(n - 1):
            cmp_count += 1
            if res[j] > res[j + 1]:
                swap_count += 1
                res[j], res[j + 1] = res[j + 1], res[j]
    return SortResult(result=res, cmp_count=cmp_count, swap_count=swap_count)


def bubble_sort_m1(a: list[int]) -> SortResult:
    """
    флаг раннего выхода: если за целый проход не было ни одного
    обмена — массив отсортирован, выходим."""
    res = a[:]
    n = len(a)
    cmp_count = 0
    swap_count = 0
    for i in range(n):
        swapped = False
        for j in range(n - 1):
            cmp_count += 1
            if res[j] > res[j + 1]:
                swap_count += 1
                res[j], res[j + 1] = res[j + 1], res[j]
                swapped = True
        if not swapped:
            break
    return SortResult(result=res, cmp_count=cmp_count, swap_count=swap_count)


def bubble_sort_m2(a: list[int]) -> SortResult:
    """
    граница последнего обмена: запоминаем позицию последнего
    обмена: всё, что правее, уже на месте. Следующий проход идёт
    только до этой позиции.
    """
    res = a[:]
    n = len(a)
    cmp_count = 0
    swap_count = 0
    r_sorted = len(a) - 1
    for i in range(n):
        r_swap = 0
        for j in range(r_sorted):
            cmp_count += 1
            if res[j] > res[j + 1]:
                swap_count += 1
                res[j], res[j + 1] = res[j + 1], res[j]
                r_swap = j + 1
        r_sorted = r_swap
    return SortResult(result=res, cmp_count=cmp_count, swap_count=swap_count)


def bubble_sort_m3(a: list[int]) -> SortResult:
    """
    шейкерная сортировка: проходы чередуют направление
    (слева-направо, затем справа-налево).
    """
    res = a[:]
    cmp_count = 0
    swap_count = 0
    reverse = False
    l = 0
    r = len(a) - 1
    while l < r:
        for j in range(r - 1, l - 1, -1) if reverse else range(l, r, 1):
            cmp_count += 1
            if res[j] > res[j + 1]:
                swap_count += 1
                res[j], res[j + 1] = res[j + 1], res[j]
        if reverse:
            l += 1
        else:
            r -= 1
        reverse = not reverse
    return SortResult(result=res, cmp_count=cmp_count, swap_count=swap_count)


def bubble_sort_m4(a: list[int]) -> SortResult:
    """
    учёт дубликатов (для набора E): если уникальных значений много
    меньше n, используйте сортировку подсчётом.
    """
    n = len(a)
    cmp_count = 0
    swap_count = 0

    line_res = defaultdict(int)
    line_max = int(n ** (1 / 2))
    for i in a:
        line_res[i] += 1
        cmp_count += 1
        if len(line_res) > line_max:
            break
    else:
        return SortResult(
            result=[k for k, v in line_res.items() for _ in range(v)],
            cmp_count=cmp_count,
            swap_count=swap_count,
        )
    res = a[:]
    for i in range(n):
        for j in range(n - i - 1):
            cmp_count += 1
            if res[j] > res[j + 1]:
                swap_count += 1
                res[j], res[j + 1] = res[j + 1], res[j]
    return SortResult(result=res, cmp_count=cmp_count, swap_count=swap_count)


test_sorts(
    bubble_sort,
    bubble_sort_m1,
    bubble_sort_m2,
    bubble_sort_m3,
    bubble_sort_m4,
)
