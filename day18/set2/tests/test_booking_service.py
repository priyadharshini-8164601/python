
import pytest
from unittest.mock import Mock, MagicMock, patch
from datetime import datetime, timedelta

from src.booking_service import (
    BookingDAO,
    PaymentGateway,
    BookingService,
    SeatUnavailableError,
    PaymentError,
    DatabaseError
)


# =====================================
# 1. FIXTURES
# =====================================

@pytest.fixture
def booking_dao():
    return Mock(spec=BookingDAO)


@pytest.fixture
def payment_gateway():
    return MagicMock(spec=PaymentGateway)


@pytest.fixture
def booking_service(booking_dao, payment_gateway):
    return BookingService(booking_dao, payment_gateway)


@pytest.fixture
def future_date():
    return datetime(2027, 1, 15)


@pytest.fixture
def sample_booking():
    return {
        "customer_name": "Priya",
        "seats": 2,
        "amount": 2000,
        "travel_date": datetime(2027, 1, 15)
    }


# =====================================
# 2. SUCCESSFUL BOOKING
# =====================================

def test_successful_booking(
    booking_service,
    booking_dao,
    payment_gateway,
    future_date
):

    payment_gateway.process_payment.return_value = True

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        result = booking_service.book_ticket(
            "Priya",
            2,
            5,
            2000,
            future_date
        )

    assert result["status"] == "Success"
    assert result["message"] == "Booking confirmed"

    payment_gateway.process_payment.assert_called_once_with(2000)

    booking_dao.save_booking.assert_called_once_with(
        result["booking"]
    )


# =====================================
# 3. PAYMENT FAILURE
# =====================================

def test_payment_failure(
    booking_service,
    booking_dao,
    payment_gateway,
    future_date
):

    payment_gateway.process_payment.return_value = False

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        with pytest.raises(PaymentError, match="Payment failed"):

            booking_service.book_ticket(
                "Priya",
                2,
                5,
                2000,
                future_date
            )

    payment_gateway.process_payment.assert_called_once_with(2000)

    booking_dao.save_booking.assert_not_called()


# =====================================
# 4. PAYMENT EXCEPTION
# =====================================

def test_payment_gateway_exception(
    booking_service,
    booking_dao,
    payment_gateway,
    future_date
):

    payment_gateway.process_payment.side_effect = RuntimeError(
        "Payment server unavailable"
    )

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        with pytest.raises(PaymentError):

            booking_service.book_ticket(
                "Priya",
                2,
                5,
                2000,
                future_date
            )

    booking_dao.save_booking.assert_not_called()


# =====================================
# 5. DATABASE FAILURE
# =====================================

def test_database_failure(
    booking_service,
    booking_dao,
    payment_gateway,
    future_date
):

    payment_gateway.process_payment.return_value = True

    booking_dao.save_booking.side_effect = RuntimeError(
        "Database connection failed"
    )

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        with pytest.raises(DatabaseError, match="Booking database failed"):

            booking_service.book_ticket(
                "Priya",
                2,
                5,
                2000,
                future_date
            )

    payment_gateway.process_payment.assert_called_once_with(2000)

    booking_dao.save_booking.assert_called_once()


# =====================================
# 6. SEAT AVAILABILITY TESTS
# =====================================

@pytest.mark.parametrize(
    "requested, available, expected",
    [
        (1, 5, True),
        (2, 5, True),
        (5, 5, True),
        (6, 5, SeatUnavailableError),
        (0, 5, ValueError),
        (-1, 5, ValueError),
        (1, -1, ValueError)
    ]
)
def test_seat_availability(
    booking_service,
    requested,
    available,
    expected
):

    if expected is True:

        assert booking_service.check_seat_availability(
            requested,
            available
        ) is True

    else:

        with pytest.raises(expected):

            booking_service.check_seat_availability(
                requested,
                available
            )


# =====================================
# 7. INVALID CUSTOMER DETAILS
# =====================================

def test_empty_customer_name(
    booking_service,
    payment_gateway,
    future_date
):

    with pytest.raises(ValueError, match="Customer name is required"):

        booking_service.book_ticket(
            "",
            2,
            5,
            2000,
            future_date
        )

    payment_gateway.process_payment.assert_not_called()


def test_invalid_amount(
    booking_service,
    payment_gateway,
    future_date
):

    with pytest.raises(ValueError, match="Amount must be positive"):

        booking_service.book_ticket(
            "Priya",
            2,
            5,
            0,
            future_date
        )

    payment_gateway.process_payment.assert_not_called()


def test_negative_amount(
    booking_service,
    payment_gateway,
    future_date
):

    with pytest.raises(ValueError):

        booking_service.book_ticket(
            "Priya",
            2,
            5,
            -100,
            future_date
        )

    payment_gateway.process_payment.assert_not_called()


# =====================================
# 8. DATE VALIDATION
# =====================================

def test_past_travel_date(
    booking_service,
    payment_gateway
):

    past_date = datetime(2026, 11, 30)

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        with pytest.raises(ValueError, match="Travel date must be in the future"):

            booking_service.book_ticket(
                "Priya",
                2,
                5,
                2000,
                past_date
            )

    payment_gateway.process_payment.assert_not_called()


def test_same_day_travel_date(
    booking_service,
    payment_gateway
):

    today = datetime(2026, 12, 1)

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = today

        with pytest.raises(ValueError, match="Travel date must be in the future"):

            booking_service.book_ticket(
                "Priya",
                2,
                5,
                2000,
                today
            )

    payment_gateway.process_payment.assert_not_called()


def test_future_travel_date(
    booking_service,
    payment_gateway,
    booking_dao,
    future_date
):

    payment_gateway.process_payment.return_value = True

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        result = booking_service.book_ticket(
            "Priya",
            2,
            5,
            2000,
            future_date
        )

    assert result["status"] == "Success"


# =====================================
# 9. MOCK INTERACTION TESTS
# =====================================

def test_dao_not_called_when_seats_unavailable(
    booking_service,
    booking_dao,
    payment_gateway,
    future_date
):

    with pytest.raises(SeatUnavailableError):

        booking_service.book_ticket(
            "Priya",
            10,
            5,
            2000,
            future_date
        )

    payment_gateway.process_payment.assert_not_called()
    booking_dao.save_booking.assert_not_called()


# =====================================
# 10. PAYMENT RETURN VALUE TEST
# =====================================

def test_payment_success_return_value(
    booking_service,
    payment_gateway,
    booking_dao,
    future_date
):

    payment_gateway.process_payment.return_value = True

    with patch("src.booking_service.datetime") as mock_datetime:

        mock_datetime.now.return_value = datetime(2026, 12, 1)

        result = booking_service.book_ticket(
            "Priya",
            1,
            5,
            1000,
            future_date
        )

    assert result["booking"]["seats"] == 1
    assert result["booking"]["amount"] == 1000

    payment_gateway.process_payment.assert_called_once_with(1000)
    booking_dao.save_booking.assert_called_once()


# =====================================
# 11. MOCK MAGIC METHOD TEST
# =====================================

def test_magicmock_payment_gateway(payment_gateway):

    assert isinstance(payment_gateway, MagicMock)

