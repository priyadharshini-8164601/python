
import pytest

from src.discount_service import DiscountService


@pytest.fixture
def discount_service():
    return DiscountService()


# =====================================
# 1. DEFECT REPRODUCTION TEST
# =====================================

def test_coupon_and_loyalty_not_applied_twice(discount_service):

    result = discount_service.calculate_discount(
        price=1000,
        coupon_discount=10,
        loyalty_discount=5
    )

    # Expected: 10% + 5% = 15%
    assert result["discount_percentage"] == 15

    assert result["discount_amount"] == 150

    assert result["final_price"] == 850


# =====================================
# 2. SINGLE COUPON TEST
# =====================================

def test_coupon_discount_only(discount_service):

    result = discount_service.calculate_discount(
        1000,
        coupon_discount=10
    )

    assert result["final_price"] == 900


# =====================================
# 3. LOYALTY DISCOUNT TEST
# =====================================

def test_loyalty_discount_only(discount_service):

    result = discount_service.calculate_discount(
        1000,
        loyalty_discount=5
    )

    assert result["final_price"] == 950


# =====================================
# 4. DISCOUNT CAP TESTS
# =====================================

@pytest.mark.parametrize(
    "coupon, loyalty, expected",
    [
        (10, 5, 15),
        (20, 10, 30),
        (25, 10, 30),
        (30, 20, 30),
        (0, 0, 0),
        (15, 15, 30)
    ]
)
def test_discount_cap(
    discount_service,
    coupon,
    loyalty,
    expected
):

    result = discount_service.calculate_discount(
        1000,
        coupon,
        loyalty
    )

    assert result["discount_percentage"] == expected


# =====================================
# 5. INVALID PRICE TESTS
# =====================================

@pytest.mark.parametrize(
    "price",
    [0, -100, -1]
)
def test_invalid_price(discount_service, price):

    with pytest.raises(ValueError, match="Price must be positive"):

        discount_service.calculate_discount(price)


# =====================================
# 6. INVALID DISCOUNT TESTS
# =====================================

@pytest.mark.parametrize(
    "coupon, loyalty",
    [
        (-5, 10),
        (10, -5),
        (-10, -5)
    ]
)
def test_negative_discount(
    discount_service,
    coupon,
    loyalty
):

    with pytest.raises(ValueError, match="Discount cannot be negative"):

        discount_service.calculate_discount(
            1000,
            coupon,
            loyalty
        )


# =====================================
# 7. ZERO DISCOUNT TEST
# =====================================

def test_no_discount(discount_service):

    result = discount_service.calculate_discount(1000)

    assert result["discount_amount"] == 0

    assert result["final_price"] == 1000


# =====================================
# 8. EXACT DISCOUNT CAP TEST
# =====================================

def test_exact_discount_cap(discount_service):

    result = discount_service.calculate_discount(
        1000,
        20,
        10
    )

    assert result["discount_percentage"] == 30

    assert result["final_price"] == 700


def test_shared_state_starts_at_zero(discount_service):

    assert DiscountService.total_calculations == 0

    discount_service.calculate_discount(1000)

    assert DiscountService.total_calculations == 1


# =====================================
# 9. DISCOUNT LIMIT EXCEPTION TESTS
# =====================================

@pytest.mark.parametrize(
    "coupon, loyalty",
    [
        (101, 0),
        (0, 101),
        (150, 20)
    ]
)
def test_discount_above_100(
    discount_service,
    coupon,
    loyalty
):

    with pytest.raises(
        ValueError,
        match="Discount cannot exceed 100"
    ):

        discount_service.calculate_discount(
            1000,
            coupon,
            loyalty
        )


# =====================================
# 10. DISCOUNT CAP BOUNDARIES
# =====================================

@pytest.mark.parametrize(
    "coupon, loyalty, expected",
    [
        (29, 0, 29),
        (30, 0, 30),
        (31, 0, 30),
        (15, 14, 29),
        (15, 15, 30),
        (20, 20, 30)
    ]
)
def test_discount_cap_boundaries(
    discount_service,
    coupon,
    loyalty,
    expected
):

    result = discount_service.calculate_discount(
        1000,
        coupon,
        loyalty
    )

    assert result["discount_percentage"] == expected


# =====================================
# 11. FINAL PRICE BOUNDARY
# =====================================

def test_maximum_discount_final_price(discount_service):

    result = discount_service.calculate_discount(
        1000,
        50,
        50
    )

    assert result["discount_amount"] == 300

    assert result["final_price"] == 700


# =====================================
# 12. SHARED STATE RESET TEST
# =====================================

def test_calculation_counter(discount_service):

    assert DiscountService.total_calculations == 0

    discount_service.calculate_discount(1000)

    assert DiscountService.total_calculations == 1
