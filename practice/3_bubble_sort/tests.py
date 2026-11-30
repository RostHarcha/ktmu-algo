from collections.abc import Callable
from dataclasses import dataclass

from base import DATA


@dataclass(frozen=True)
class SortResult:
    result: list[int]
    cmp_count: int
    swap_count: int


type SortFunc = Callable[[list[int]], SortResult]


def test_sort(func: SortFunc) -> dict[str, SortResult]:
    print(f"Test {func.__name__}:")
    results: dict[str, SortResult] = {}
    for name, data in DATA.items():
        print(f"\t{name}: ", end="")
        expected = sorted(data.copy())
        actual = func(data.copy())
        if expected == actual.result:
            print(f"pass. cmp={actual.cmp_count} swp={actual.swap_count}")
        else:
            print("error.")
        results[name] = actual
    return results


def test_sorts(*funcs: SortFunc) -> None:
    table = [
        "| Sort | A_cmp | A_swp | B_cmp | B_swp | C_cmp | C_swp | D_cmp | D_swp | E_cmp | E_swp |",
        "| --- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |",
    ]
    for func in funcs:
        results = test_sort(func)
        results_str = " | ".join(
            f"{results[k].cmp_count} | {results[k].swap_count}" for k in DATA
        )
        table.append(f"| {func.__name__} | {results_str} |")
    print("\n".join(table))
