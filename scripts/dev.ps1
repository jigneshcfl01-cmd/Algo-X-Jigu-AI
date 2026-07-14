$ErrorActionPreference = "Stop"

docker compose -f docker/docker-compose.yml up -d
pnpm dev

