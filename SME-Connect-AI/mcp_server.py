from typing import Literal
from mcp.server.fastmcp import FastMCP
from knowledge import Knowledge

mcp=FastMCP("sme-knowledge")
kb=Knowledge()

@mcp.tool()
def find_support(category: Literal["finance","training","market"]) -> list[dict]:
    """Read-only lookup of inferred support programs; eligibility remains unknown."""
    return kb.find(category)

if __name__=="__main__":
    mcp.run(transport="stdio")
