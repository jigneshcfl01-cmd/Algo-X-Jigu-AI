from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_root_files_exist() -> None:
    required_files = [
        "README.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "CHANGELOG.md",
        "ROADMAP.md",
        "package.json",
        "pyproject.toml",
        ".env.example",
    ]

    for file_name in required_files:
        assert (ROOT / file_name).exists(), f"Missing required file: {file_name}"


def test_required_workspace_directories_exist() -> None:
    required_dirs = [
        "apps/web",
        "apps/api",
        "apps/admin",
        "apps/worker",
        "apps/scheduler",
        "packages/broker-sdk",
        "packages/market-data-sdk",
        "packages/strategy-sdk",
        "plugins/angel",
        "plugins/dhan",
        "strategies/breakout1",
        "strategies/emapullback",
        "watchlists",
        "docs",
    ]

    for dir_name in required_dirs:
        assert (ROOT / dir_name).is_dir(), f"Missing required directory: {dir_name}"
