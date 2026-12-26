from pathlib import Path

from .workspace import files

SIGNALS = {
    "python": [".py", "pyproject.toml", "requirements.txt"],
    "javascript": [".js", ".ts", "package.json"],
    "rust": ["Cargo.toml"],
    "go": ["go.mod"],
    "java": [".java", "pom.xml"],
    "build": ["Makefile", "Dockerfile", "build.gradle"],
    "packages": ["uv.lock", "package-lock.json", "yarn.lock", "pnpm-lock.yaml"],
    "agents": ["AGENTS.md", "AGENTS.override.md"],
    "docs": ["README.md", "docs/"],
    "architecture": ["adr/", "ARCHITECTURE.md"],
    "tests": ["test", "spec."],
    "static": ["ruff", "eslint", "mypy", "tsconfig"],
    "ci": [".github/workflows/", ".gitlab-ci.yml"],
    "interfaces": ["openapi", "proto", "api/"],
    "conventions": [".editorconfig", "CONTRIBUTING.md"],
}


def inspect(root):
    names = list(files(root))
    report = {
        k: [n for n in names if any(x in n for x in hints)][:20]
        for k, hints in SIGNALS.items()
    }
    report["frameworks"] = []
    for n in names:
        if Path(n).name in ("requirements.txt", "pyproject.toml", "package.json"):
            with (root / n).open("rb") as stream:
                content = stream.read(65536).lower()
            report["frameworks"] += [
                k
                for k in (
                    "django",
                    "fastapi",
                    "flask",
                    "react",
                    "vue",
                    "next",
                    "pytest",
                    "ruff",
                    "mypy",
                )
                if k.encode() in content
            ]
    return {
        "observed": {k: v for k, v in report.items() if v},
        "missing_signals": [k for k, v in report.items() if not v],
        "recommendation": "Preserve existing tools. Map documented checks and confirm unobserved interfaces.",
    }
