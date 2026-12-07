
from datetime import datetime


class BookingError(Exception):
    pass


class SeatUnavailableError(BookingError):
    pass


class PaymentError(BookingError):
    pass


class DatabaseError(BookingError):
    pass


class BookingDAO:
    def save_booking(self, booking):
        raise NotImplementedError


class PaymentGateway:
    def process_payment(self, amount):
        raise NotImplementedError


class BookingService:

    def __init__(self, booking_dao, payment_gateway):
        self.booking_dao = booking_dao
        self.payment_gateway = payment_gateway

    def check_seat_availability(self, requested_seats, available_seats):

        if requested_seats <= 0:
            raise ValueError("Requested seats must be positive")

        if available_seats < 0:
            raise ValueError("Available seats cannot be negative")

        if requested_seats > available_seats:
            raise SeatUnavailableError("Seats not available")

        return True

    def book_ticket(
        self,
        customer_name,
        requested_seats,
        available_seats,
        amount,
        travel_date
    ):

        # Validate customer details
        if not customer_name:
            raise ValueError("Customer name is required")

        if amount <= 0:
            raise ValueError("Amount must be positive")

        # Check seat availability
        self.check_seat_availability(
            requested_seats,
            available_seats
        )

        # Validate travel date
        if travel_date.date() <= datetime.now().date():
            raise ValueError("Travel date must be in the future")

        # Process payment
        
        # Process payment
        try:
            payment_status = self.payment_gateway.process_payment(amount)
        except Exception as error:
            raise PaymentError("Payment gateway failed") from error

        if payment_status is not True:
            raise PaymentError("Payment failed")


        # Prepare booking
        booking = {
            "customer_name": customer_name,
            "seats": requested_seats,
            "amount": amount,
            "travel_date": travel_date
        }

        # Save booking
        try:
            self.booking_dao.save_booking(booking)
        except Exception as error:
            raise DatabaseError("Booking database failed") from error

        return {
            "status": "Success",
            "message": "Booking confirmed",
            "booking": booking
        }
