import db
import services


def create_test_order():
    """Create a temporary confirmed order for FR-7 testing."""
    with db.get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO orders (
                user_id,
                ship_name,
                ship_address,
                ship_city,
                ship_postal_code,
                subtotal_cents,
                tax_cents,
                shipping_cents,
                total_cents,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                2,
                "FR7 Test Customer",
                "123 Test Street",
                "Waterloo",
                "N2L 3G1",
                10000,
                1300,
                1500,
                12800,
                "Confirmed"
            )
        )

        return cursor.lastrowid


def delete_test_order(order_id):
    """Remove the temporary order after testing."""
    with db.get_connection() as conn:
        conn.execute(
            "DELETE FROM orders WHERE order_id = ?",
            (order_id,)
        )


def test_get_order_status():
    order_id = create_test_order()

    try:
        order = services.get_order_status(order_id)

        assert order is not None
        assert order["order_id"] == order_id
        assert order["status"] == "Confirmed"

        missing = services.get_order_status(999999)
        assert missing is None

        print(
            "[PASS] FR-7 View Order Status "
            "Test Passed Successfully!"
        )

    finally:
        delete_test_order(order_id)


def test_advance_order_status():
    order_id = create_test_order()

    try:
        assert services.advance_order_status(order_id) == "Processing"
        assert services.advance_order_status(order_id) == "Shipping"
        assert services.advance_order_status(order_id) == "Delivered"

        # Delivered orders should remain delivered.
        assert services.advance_order_status(order_id) == "Delivered"

        order = services.get_order_status(order_id)
        assert order["status"] == "Delivered"

        print(
            "[PASS] FR-7 Order Tracking Progress "
            "Test Passed Successfully!"
        )

    finally:
        delete_test_order(order_id)


if __name__ == "__main__":
    test_get_order_status()
    test_advance_order_status()

    print("All FR-7 tests passed!")
