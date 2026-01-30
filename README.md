# AWS Bedrock AgentCore MCP Server

A deployable MCP (Model Context Protocol) server for AWS Bedrock AgentCore, designed for deployment on TrueFoundry.

## Overview

This repository wraps the official [AWS Bedrock AgentCore MCP Server](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/mcp-getting-started.html) and exposes it as an HTTP service using FastMCP at the `/mcp` endpoint.

## Features

The MCP server provides the following tools:

- `search_agentcore_docs` - Search Amazon Bedrock AgentCore documentation
- `fetch_agentcore_doc` - Fetch specific Amazon Bedrock AgentCore documentation pages

## Deployment on TrueFoundry

### Prerequisites

1. A TrueFoundry account with a workspace configured
2. AWS credentials configured (for the MCP server to access AWS services)

### Deploy as a Service

1. **Create a new Service** in TrueFoundry

2. **Configure the service:**
   - **Image**: Build from this repository's Dockerfile
   - **Port**: `3000`
   - **Endpoint**: The service will expose `/mcp` endpoint

3. **Set Environment Variables** (optional):
   ```
   PORT=3000
   HOST=0.0.0.0
   FASTMCP_LOG_LEVEL=INFO
   AWS_ACCESS_KEY_ID=<your-aws-access-key>
   AWS_SECRET_ACCESS_KEY=<your-aws-secret-key>
   AWS_REGION=<your-aws-region>
   ```

4. **Deploy** the service

### Get MCP URI

After deployment, your MCP URI will be:
```
https://<your-service-url>/mcp
```

## Using the MCP Server

### Add to Cursor

Add the following to your `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "aws-agentcore": {
      "url": "https://<your-truefoundry-service-url>/mcp"
    }
  }
}
```

### Add to Claude Code

Add the following to `~/.claude/mcp.json`:

```json
{
  "mcpServers": {
    "aws-agentcore": {
      "url": "https://<your-truefoundry-service-url>/mcp"
    }
  }
}
```

### Add to Kiro

Add the following to `.kiro/settings/mcp.json`:

```json
{
  "mcpServers": {
    "aws-agentcore": {
      "url": "https://<your-truefoundry-service-url>/mcp"
    }
  }
}
```

## Local Development

### Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server (default port 3000)
python main.py

# Or with custom port
PORT=3001 python main.py
```

### Run with Docker

```bash
# Build the image
docker build -t aws-agentcore-mcp .

# Run the container
docker run -p 3000:3000 \
  -e AWS_ACCESS_KEY_ID=<your-key> \
  -e AWS_SECRET_ACCESS_KEY=<your-secret> \
  -e AWS_REGION=us-east-1 \
  aws-agentcore-mcp
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Port to run the server on | `3000` |
| `HOST` | Host to bind to | `0.0.0.0` |
| `FASTMCP_LOG_LEVEL` | Log level (DEBUG, INFO, WARNING, ERROR) | `INFO` |
| `AWS_ACCESS_KEY_ID` | AWS Access Key ID | - |
| `AWS_SECRET_ACCESS_KEY` | AWS Secret Access Key | - |
| `AWS_REGION` | AWS Region | - |

## References

- [AWS Bedrock AgentCore MCP Documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/mcp-getting-started.html)
- [FastMCP](https://github.com/jlowin/fastmcp) - Python MCP framework
- [TrueFoundry Documentation](https://docs.truefoundry.com)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## License

MIT

