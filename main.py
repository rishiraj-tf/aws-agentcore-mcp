#!/usr/bin/env python3
"""
AWS Bedrock AgentCore MCP Server HTTP Wrapper

Runs the AWS Bedrock AgentCore MCP server with HTTP transport.
"""

import os
import sys

# Ensure cache is ready before importing the server
from awslabs.amazon_bedrock_agentcore_mcp_server.utils import cache
cache.ensure_ready()

# Import the MCP server
from awslabs.amazon_bedrock_agentcore_mcp_server.server import mcp


def main():
    """Run the AWS Bedrock AgentCore MCP server with HTTP transport."""
    port = int(os.environ.get("PORT", "3000"))
    host = os.environ.get("HOST", "0.0.0.0")

    # Configure server settings
    mcp.settings.host = host
    mcp.settings.port = port
    
    # Disable DNS rebinding protection for production deployment
    # This allows requests from any host (e.g., gateway.truefoundry.ai)
    mcp.settings.transport_security.enable_dns_rebinding_protection = False

    print("=" * 60)
    print("AWS Bedrock AgentCore MCP Server")
    print("=" * 60)
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"MCP endpoint: http://{host}:{port}/mcp")
    print("=" * 60)
    sys.stdout.flush()

    # Run the MCP server with streamable HTTP transport
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
