# AWS Bedrock AgentCore MCP Server
# Deployable as a service on TrueFoundry with /mcp endpoint

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies and uv
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/* \
    && curl -LsSf https://astral.sh/uv/install.sh | sh

# Add uv to PATH
ENV PATH="/root/.local/bin:$PATH"

# Copy application files
COPY requirements.txt .
COPY main.py .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Pre-fetch the MCP server package to speed up startup
RUN uvx awslabs.amazon-bedrock-agentcore-mcp-server@latest --help || true

# Environment variables
ENV PORT=3000
ENV HOST=0.0.0.0
ENV FASTMCP_LOG_LEVEL=INFO

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000/mcp || exit 1

# Start the application
CMD ["python", "main.py"]

