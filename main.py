"""
AWS Bedrock AgentCore MCP Server HTTP Wrapper

This module wraps the AWS Bedrock AgentCore MCP server and exposes it
via HTTP with SSE (Server-Sent Events) transport for deployment on TrueFoundry.
"""

import os
import subprocess
import sys


def main():
    """Run the AWS Bedrock AgentCore MCP server with SSE transport."""
    port = os.environ.get("PORT", "3000")
    host = os.environ.get("HOST", "0.0.0.0")
    log_level = os.environ.get("FASTMCP_LOG_LEVEL", "INFO")
    
    # Set environment variables
    env = os.environ.copy()
    env["FASTMCP_LOG_LEVEL"] = log_level
    
    print(f"Starting AWS Bedrock AgentCore MCP Server")
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"Log Level: {log_level}")
    print(f"MCP endpoint will be available at: http://{host}:{port}/mcp")
    print("-" * 50)
    
    # Run the MCP server using uvx with SSE transport
    # The awslabs MCP server supports SSE transport via FastMCP
    cmd = [
        "uvx",
        "awslabs.amazon-bedrock-agentcore-mcp-server@latest",
        "--transport", "sse",
        "--host", host,
        "--port", port,
    ]
    
    try:
        process = subprocess.run(cmd, env=env)
        sys.exit(process.returncode)
    except FileNotFoundError as e:
        print(f"Error: uvx not found. Make sure uv is installed.")
        print(f"Details: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nShutting down MCP server...")
        sys.exit(0)


if __name__ == "__main__":
    main()
