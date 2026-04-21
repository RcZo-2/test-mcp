# 1. Use the pre-release Python 3.14 slim image
FROM python:3.14-rc-slim

# 2. Copy the latest uv binaries directly from Astral's official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# 3. Set the working directory inside the container
WORKDIR /workspace

# 4. Install the third-party dependencies required by your imports using uv
RUN uv pip install --system requests mcp

# 5. Copy the contents of the current directory (which is project_dir) into the container
COPY . /workspace/

# 6. Command to run the application
CMD ["python", "app/main.py"]