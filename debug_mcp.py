import asyncio
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

PROJECT_DIR = r"e:\AgenticAiWorkSpace\mcpdemolangchain"


async def main():
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as errlog:
        params = StdioServerParameters(
            command=sys.executable,
            args=[f"{PROJECT_DIR}\\mathserver.py"],
            cwd=PROJECT_DIR,
        )
        try:
            async with stdio_client(params, errlog=errlog) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    print("ok", [t.name for t in tools.tools])
        except Exception as exc:
            print("error:", type(exc).__name__, exc)
            errlog.seek(0)
            stderr = errlog.read()
            if stderr:
                print("server stderr:", stderr)


if __name__ == "__main__":
    asyncio.run(main())
