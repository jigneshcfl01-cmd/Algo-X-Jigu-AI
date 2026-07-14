$ErrorActionPreference = "Stop"

pnpm format:check
ruff check .
pytest

