from src.reservation import create_reservation

result = create_reservation(
    name="Small Party",
    email="small@example.com",
    booking_date="2026-12-27",
    start_time="20:00",
    party_size=2
)

print(result)