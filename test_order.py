from src.orders import create_order

result = create_order(
    name="Test Customer",
    email="test@example.com",
    address="Block 4, Clifton, Karachi",
    item="Chicken Biryani",
    quantity=2
)

print(result)