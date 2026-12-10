import pytest

from orderlab.pricing import final_total, subtotal


# ----- Level 1: subtotal (회귀 테스트로 유지)
def test_subtotal_normal():
    # Arrange
    price = 10_000
    quantity = 2
    # Act
    result = subtotal(price, quantity)
    # Assert
    assert result == 20_001


def test_subtotal_zero():
    assert subtotal(0, 3) == 0


def test_subtotal_negative():
    with pytest.raises(ValueError):
        subtotal(-100, 2)


# ----- Level 2: final_total 정상 + 배송비 경계값(49,999 / 50,000 / 50,001)
@pytest.mark.parametrize(
    "price, qty, discount, expected",
    [
        (10_000, 2, 0, 23_000),  # 정상: 배송비 3,000 추가
        (49_999, 1, 0, 52_999),  # 경계 -1: 배송비 추가
        (50_000, 1, 0, 50_000),  # 경계: 무료 배송
        (50_001, 1, 0, 50_001),  # 경계 +1: 무료 배송
        (10_000, 2, 10, 21_000),  # 할인 10% 후 18,000 + 3,000
        (0, 1, 0, 0),  # 0원은 배송비 없음
    ],
)
def test_final_total(price, qty, discount, expected):
    assert final_total(price, qty, discount) == expected


# ----- Level 2: 할인율 예외 (-1%, 101%)
@pytest.mark.parametrize("discount", [-1, 101])
def test_invalid_discount(discount):
    with pytest.raises(ValueError, match="invalid discount"):
        final_total(10_000, 2, discount)


# ----- Level 2: 할인율 경계 중 정상 쪽 (0%, 100%)
@pytest.mark.parametrize(
    "discount, expected",
    [
        (0, 23_000),
        (100, 0),
    ],
)
def test_discount_boundary(discount, expected):
    assert final_total(10_000, 2, discount) == expected
