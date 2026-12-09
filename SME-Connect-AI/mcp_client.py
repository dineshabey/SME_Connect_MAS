import asyncio
import sys
import os
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def lookup(category):
    if category not in {"finance","training","market"}:
        raise ValueError("Invalid category")
    server=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("mcp_server.py"))],env={"PYTHONPATH":os.environ.get("PYTHONPATH","")})
    async with asyncio.timeout(20):
        async with stdio_client(server) as (read,write):
            async with ClientSession(read,write) as session:
                await session.initialize()
                result=await session.call_tool("find_support",{"category":category})
                if result.isError:
                    raise RuntimeError("Knowledge tool failed")
                return result.structuredContent

if __name__=="__main__":
    print(asyncio.run(lookup("finance")))
