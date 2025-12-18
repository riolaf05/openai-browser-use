from browser_use import Agent, Browser, ChatOpenAI
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def main():
    llm = ChatOpenAI(model="gpt-4.1-mini")

    browser = Browser(
        headless=False,  # Show browser window
        window_size={'width': 1000, 'height': 700},  # Set window size
    )
    task = "Cerca ristoranti vicino via apuania 16 Roma su https://glovoapp.com/it/it"
    agent = Agent(task=task, 
                  llm=llm, 
                  browser=browser
                  )
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())