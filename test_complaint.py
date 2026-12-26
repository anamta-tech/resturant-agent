from src.complaints import create_complaint

result = create_complaint(
    order_id="ORD-12345678",
    description="My food arrived cold."
)

print(result)
