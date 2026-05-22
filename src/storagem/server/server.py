import os
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import AsyncIterator

from mcp import ServerSession
from mcp.server.fastmcp import Context, FastMCP

from storagem.db.client import StoragemClient
from storagem.db.schema import QueryInput, QueryResponse, SchemaResponse, StatsResponse
from storagem.tools.basic import get_schema as root_get_schema
from storagem.tools.basic import get_stats as root_get_stats
from storagem.tools.basic import query_raw as root_query_raw
from storagem.tools.registry import TOOL_REGISTRY

STORAGEM_DATA_PATH = os.environ.get("STORAGEM_DATA_PATH")
STORAGEM_DB_PATH = os.environ.get("STORAGEM_DB_PATH")


@dataclass
class StoragemContext:
    db_client: StoragemClient


@asynccontextmanager
async def storagem_lifespan(server: FastMCP) -> AsyncIterator[StoragemContext]:
    if STORAGEM_DATA_PATH is None and STORAGEM_DB_PATH is None:
        raise Exception("STORAGEM_DATA_PATH and STORAGEM_DB_PATH not found")
    db_client = StoragemClient(data_path=STORAGEM_DATA_PATH, db_path=STORAGEM_DB_PATH)
    try:
        yield StoragemContext(db_client=db_client)
    finally:
        db_client.destroy()


mcp = FastMCP("Storagem", lifespan=storagem_lifespan)


@mcp.tool("get_schema", description=TOOL_REGISTRY["get_schema"].description)
def get_schema(ctx: Context[ServerSession, StoragemContext]) -> SchemaResponse:
    db_client = ctx.request_context.lifespan_context.db_client
    return root_get_schema(db_client)


@mcp.tool(
    "get_stats",
    description=TOOL_REGISTRY["get_stats"].description,
)
def get_stats(ctx: Context[ServerSession, StoragemContext]) -> StatsResponse:
    db_client = ctx.request_context.lifespan_context.db_client
    return root_get_stats(db_client)


@mcp.tool(
    "query_raw",
    description=TOOL_REGISTRY["query_raw"].description,
)
def query_raw(
    query: QueryInput, ctx: Context[ServerSession, StoragemContext]
) -> QueryResponse:
    db_client = ctx.request_context.lifespan_context.db_client
    return root_query_raw(db_client, query)


def main():
    mcp.run(transport="streamable-http")
