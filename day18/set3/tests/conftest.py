
import pytest

from src.discount_service import DiscountService


@pytest.fixture(autouse=True)
def reset_shared_state():
    DiscountService.total_calculations = 0

    yield

    DiscountService.total_calculations = 0
