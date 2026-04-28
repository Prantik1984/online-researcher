import asyncio
from WebTools.WebSearchAgent import WebSearchAgent
from dotenv import load_dotenv

async def main():
    load_dotenv(override=True)
    websearchagent=WebSearchAgent()
    await websearchagent.Search("Latest AI Agent frameworks in 2025")

if __name__ == "__main__":
    asyncio.run(main())