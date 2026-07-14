.PHONY: bootstrap check format test infra-up infra-down

bootstrap:
	powershell -ExecutionPolicy Bypass -File scripts/bootstrap.ps1

check:
	powershell -ExecutionPolicy Bypass -File scripts/check.ps1

format:
	powershell -ExecutionPolicy Bypass -File scripts/format.ps1

test:
	powershell -ExecutionPolicy Bypass -File scripts/test.ps1

infra-up:
	docker compose -f docker/docker-compose.yml up -d

infra-down:
	docker compose -f docker/docker-compose.yml down

