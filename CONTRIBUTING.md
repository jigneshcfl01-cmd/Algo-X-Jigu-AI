# Contributing

AlgoX AI follows architecture-first development. Do not implement a feature until the corresponding requirements, architecture, acceptance criteria, and test plan are approved.

## Development Rules

- Follow Clean Architecture, SOLID, dependency injection, repository pattern, service layer, plugin architecture, and event-driven design.
- Do not hardcode brokers, market data providers, watchlists, leverage, capital allocation, or strategy defaults.
- Do not call broker APIs directly from strategies.
- Do not access the database directly from the frontend.
- Keep business logic out of controllers and UI components.
- Add tests and documentation with every change.

## Branch Rules

- `main` is protected.
- `develop` is the integration branch.
- Use `feature/*`, `bugfix/*`, and `hotfix/*` branches.
- Every pull request requires review and passing CI.

## Pull Request Checklist

- Architecture rules followed
- Tests added or updated
- Documentation updated
- Audit and logging considered
- Security implications reviewed
- Configuration used instead of hardcoding

