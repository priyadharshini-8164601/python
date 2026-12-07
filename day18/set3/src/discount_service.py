
class DiscountService:

    MAX_DISCOUNT = 30

    # Shared state for demonstrating autouse fixture
    total_calculations = 0

    def calculate_discount(
        self,
        price,
        coupon_discount=0,
        loyalty_discount=0
    ):

        DiscountService.total_calculations += 1

        # Validate price
        if price <= 0:
            raise ValueError("Price must be positive")

        # Validate discounts
        if coupon_discount < 0 or loyalty_discount < 0:
            raise ValueError("Discount cannot be negative")

        if coupon_discount > 100 or loyalty_discount > 100:
            raise ValueError("Discount cannot exceed 100")

        # FIXED LOGIC:
        # Apply each discount only once
        total_discount = coupon_discount + loyalty_discount

        # Apply maximum discount cap
        total_discount = min(
            total_discount,
            self.MAX_DISCOUNT
        )

        discount_amount = price * total_discount / 100

        final_price = price - discount_amount

        return {
            "original_price": price,
            "discount_percentage": total_discount,
            "discount_amount": discount_amount,
            "final_price": final_price
        }
