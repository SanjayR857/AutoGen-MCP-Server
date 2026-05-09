import asyncio
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams

async def main():
    print("Creating params", flush=True)
    params = StdioServerParams(command='uvx', args=['mcp-server-time', '--local-timezone=America/New_York'])
    print("Starting workbench", flush=True)
    async with McpWorkbench(server_params=params) as workbench:
        print("Listing tools", flush=True)
        tools = await workbench.list_tools()
        print(f"Tools: {tools}", flush=True)

asyncio.run(main())
