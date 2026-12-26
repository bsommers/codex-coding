import re
from pathlib import Path

from .workspace import safe


def authorize(root, name):
    path = safe(root, name)
    if any(
        x.startswith(".")
        or x.lower()
        in {
            "agents.md",
            "agents.override.md",
            "makefile",
            "docs",
            "secrets",
            "credentials",
            "spec",
            "node_modules",
            "venv",
            "build",
            "dist",
        }
        for x in Path(name).parts
    ) or path.suffix.lower() not in {
        ".py",
        ".md",
        ".js",
        ".ts",
        ".rs",
        ".go",
        ".java",
        ".txt",
        ".css",
        ".html",
    }:
        raise ValueError("file outside runner policy")
    return path


def clean(body):
    if len(body.encode()) > 65536 or re.search(
        r'(?i)sk-[a-z0-9_-]{16,}|-----BEGIN .*PRIVATE KEY|(?:password|api[_-]?key|token|secret)\s*[:=]\s*["\x27]?[^\s]{6,}',
        body,
    ):
        raise ValueError("sensitive or oversized context")
    return body


def ownership(mapping):
    seen: set[Path] = set()
    for owner, names in mapping.items():
        for name in names:
            p = Path(name)
            if (
                p.is_absolute()
                or ".." in p.parts
                or any(p == q or p in q.parents or q in p.parents for q in seen)
            ):
                raise ValueError(f"overlap or invalid scope for {owner}")
            seen.add(p)
    return True
