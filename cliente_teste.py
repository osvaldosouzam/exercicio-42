# cliente_teste.py
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _parse_tool_result(result):
    """Extrai o payload JSON retornado por uma tool MCP."""
    if getattr(result, "structuredContent", None) is not None:
        structured = result.structuredContent
        if isinstance(structured, dict) and list(structured.keys()) == ["result"]:
            return structured["result"]
        return structured

    content = result.content or []
    if len(content) == 1:
        return json.loads(content[0].text)
    return [json.loads(item.text) for item in content]


async def main() -> dict:
    server_path = str(Path(__file__).resolve().parent / "servidor_mcp.py")
    params = StdioServerParameters(command=sys.executable, args=[server_path])
    with open(os.devnull, "w", encoding="utf-8") as devnull:
        async with stdio_client(params, errlog=devnull) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                tools = await session.list_tools()
                nomes = [t.name for t in tools.tools]

                criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
                listar = await session.call_tool("listar_tarefas", {})

                return {
                    "tools": nomes,
                    "criar_resultado": _parse_tool_result(criar),
                    "listar_resultado": _parse_tool_result(listar),
                }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
