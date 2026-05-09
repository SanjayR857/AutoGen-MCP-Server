from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
import asyncio
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams
from dotenv import load_dotenv
import os
load_dotenv()

async def main():

    params = StdioServerParams(
        command="python",
        args=["-m", "mcp_server_time", "--local-timezone=America/New_York"]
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
    
    async with McpWorkbench(server_params=params) as workbench:
        agent = AssistantAgent(
            name="Agent",
            system_message="You are a helpful assistant.",
            model_client=model,
            workbench=workbench,
        )

        task = "What time is it now in Tehran?"

        async for msg in agent.run_stream(task=task):
            print('--' * 20)
            print(msg)

if __name__ == "__main__":
    asyncio.run(main())
