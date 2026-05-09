import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import StdioServerParams, mcp_server_tools
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import FunctionCallTermination, TextMentionTermination

from dotenv import load_dotenv
import os
load_dotenv()

System_message = """You are a helpful assistant that can use the following tools to answer user queries. Always use the tools
when necessary. If the user query is not clear, ask follow up questions to get more clarity. Always use the tools when necessary."""


async def config():
    params  = StdioServerParams(
        command="npx",
        args= ['-y', 'mcp-remote','https://mcp.notion.com/mcp'],
        env = {
            "NOTION_TOKEN": os.getenv("Notion_token")
        }, 
        read_timeout_seconds=20
    )

    model = OpenAIChatCompletionClient(
        base_url=os.getenv("base_url"),
        model=os.getenv("model"),
        api_key=os.getenv("api_key"),
        model_info={
            "json_output": False,
            "function_calling": True,
            "vision": False,
            "family": "gpt",
            "structured_output": False,
        },
    )

    mcp_tools = await mcp_server_tools(params)

    agent = AssistantAgent(
        name="NOTION_AGENT",
        system_message=System_message,
        model_client=model,
        tools=mcp_tools,
        reflection_enabled=True,
    )

    team = RoundRobinGroupChat(
        participants=[agent],
        max_turns=5,
        termination_condition=TextMentionTermination(text="goodbye"),
    )

    return team


async def orchestrator(team,task):
    async for msg in team.run_stream(task=task):
        yield msg


async def main():
    team = await config()
    task = "Find the total number of pages in my Notion workspace and list the names of the first 5 pages."
    
    async for msg in orchestrator(team,task):
        print('--' * 100)
        print(msg)
    

if __name__ == "__main__":
    asyncio.run(main())
