from dis import Instruction
from os import name
from unittest import result
from agents import Agent, WebSearchTool, trace, Runner
from agents.model_settings import ModelSettings
class WebSearchAgent:
    def __init__(self) -> None:
        self.instructions="You are a research assistant. Given a search term, you search the web for that term and \
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 \
words. Capture the main points. Write succintly, no need to have complete sentences or good \
grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the \
essence and ignore any fluff. Do not include any additional commentary other than the summary itself."

    async def Search(self,searchString:str):
         """
            This is a dummy class used for demonstration purposes.
         """
         search_agent=Agent(
            name="Search Agent",
            instructions=self.instructions,
            tools=[WebSearchTool(search_context_size="low")],
            model="gpt-4o-mini",
            model_settings=ModelSettings(tool_choice="required"),
         )

         with trace("Search"):
            result = await Runner.run(search_agent, searchString)
            print(result)
