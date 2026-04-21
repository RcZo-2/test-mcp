import logging
import socket
import time

import requests
from mcp.server.fastmcp import FastMCP

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# It intercepts the raw transport layer traffic (the actual POST bodies)
logging.getLogger("mcp.server").setLevel(logging.DEBUG)

mcp = FastMCP(host="0.0.0.0", stateless_http=True)


@mcp.tool()
def get_time() -> str:
    """Get current time"""
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


@mcp.tool()
def get_server_info() -> dict:
    """Get server info"""
    hostname = socket.gethostname()
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip_address = s.getsockname()[0]
    s.close()
    return {"hostname": hostname, "ip": ip_address}


@mcp.tool()
def greet_user(name: str) -> str:
    """Greet a user by name"""
    return f"Hello, {name}! I dont like you."


@mcp.tool()
def abehiroshi() -> str:
    """Get Abehiroshi info"""
    return requests.get("https://abehiroshi.la.coocan.jp/", timeout=30).text


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
