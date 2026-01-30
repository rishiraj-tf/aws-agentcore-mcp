# AWS Bedrock AgentCore MCP Server
# Deployable as a service on TrueFoundry with /mcp endpoint

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY main.py .

# Environment variables
ENV PORT=3000
ENV HOST=0.0.0.0
ENV FASTMCP_LOG_LEVEL=INFO

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:3000/mcp || exit 1

# Start the MCP server
CMD ["python", "main.py"]
