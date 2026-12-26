import asyncio
from src.gemini_agent import ask_restaurant_agent

async def main():
    question = "What are your restaurant opening hours?"
    answer = await ask_restaurant_agent(question)

    print("\nRestaurant Agent Answer:")
    print(answer)

if __name__ == "__main__":
    asyncio.run(main())