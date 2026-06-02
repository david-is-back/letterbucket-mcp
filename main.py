#!/usr/bin/env python3
"""
LetterBucket MCP Demo
Connects to the LetterBucket knowledge base MCP server and searches documentation.

Install:  pip install mcp httpx
Usage:    python main.py "your search query"
          python main.py "how to set up a custom domain"
          python main.py "subscriber segments"
"""

import argparse
import asyncio
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

MCP_URL = "https://docs.letterbucket.com/mcp"


async def search(query: str) -> None:
    async with streamablehttp_client(MCP_URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            print(f'🔍 Searching: "{query}"')
            print("─" * 50)

            result = await session.call_tool(
                "search_letter_bucket_knowledge_base",
                {"query": query},
            )

            if not result.content:
                print("No results found.")
                return

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search the LetterBucket knowledge base via MCP",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            '  python main.py "how to set up a custom domain"\n'
            '  python main.py "subscriber segments"\n'
            '  python main.py "welcome email automation"\n'
        ),
    )
    parser.add_argument(
        "query",
        nargs="?",
        default="how to get started with LetterBucket",
        help="Search query (default: 'how to get started with LetterBucket')",
    )
    args = parser.parse_args()

    try:
        asyncio.run(search(args.query))
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
