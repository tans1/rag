FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml .
COPY uv.lock .
RUN pip install uv && uv sync --no-dev

COPY src ./src

CMD ["uv", "run", "uvicorn", "src.server:app", "--reload"]
