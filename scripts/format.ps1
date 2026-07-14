$ErrorActionPreference = "Stop"

pnpm format
ruff check . --fix
ruff format .

