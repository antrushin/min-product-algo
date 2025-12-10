import pytest
from src.solution import min_product_pair

@pytest.mark.parametrize("nums, expected", [
    # 1. Обычный случай (смешанные числа)
    ([-10, -3, 5, 6, -20], -120),  # -20 * 6

    # 2. Только положительные
    ([1, 10, 2, 5], 2),            # 1 * 2

    # 3. Только отрицательные
    ([-5, -2, -9, -1], 2),         # -2 * -1

    # 4. С нулем
    ([-10, 0, 5, 10], -100),       # -10 * 10
    ([-5, 0, 5], -25),             # -5 * 5
    ([0, 5, 2], 0),                # 0 * 2

    # 5. Массив из двух эл-тов
    ([5, -3], -15),

    # 6. Дубликаты
    ([-5, -5, 2, 3], -15),         # -5 * 3


])

def test_min_product_logic(nums, expected):
    assert min_product_pair(nums) == expected

def test_empty_or_single():
    assert min_product_pair([]) is None
    assert min_product_pair([1]) is None