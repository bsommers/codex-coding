import hashlib
import json
import os
import tempfile
from pathlib import Path

SKIP = {
    ".git",
    ".aws",
    ".codex",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".mypy_cache",
    ".ruff_cache",
    ".pytest_cache",
    "dist",
    "build",
    ".codegraph",
}


def safe(root: Path, name: str) -> Path:
    p = Path(name)
    if (
        not p.parts
        or p.is_absolute()
        or ".." in p.parts
        or p.as_posix() != name
        or ".git" in p.parts
        or "\\" in name
    ):
        raise ValueError(f"unsafe path {name}")
    path = root
    for part in p.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError(f"symlink {name}")
    if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
        raise ValueError(f"unsafe file {name}")
    return path


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(data.encode())
    if path.exists():
        os.chmod(f.name, path.stat().st_mode & 0o777)
    os.replace(f.name, path)


def save(root, name, value):
    write(safe(root, ".harness/" + name), json.dumps(value, indent=2) + "\n")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def read(root, name, default=None):
    p = safe(root, ".harness/" + name)
    return (
        json.loads(p.read_text(), object_pairs_hook=unique_keys)
        if p.exists()
        else default
    )


def files(root):
    for base, dirs, names in os.walk(root):
        d = Path(base)
        dirs[:] = sorted(
            x
            for x in dirs
            if x not in SKIP
            and not x.endswith(".egg-info")
            and not (d / x).is_symlink()
        )
        for n in sorted(names):
            path = d / n
            key = path.relative_to(root).as_posix()
            if ".harness" in path.relative_to(root).parts and key not in {
                ".harness/config.toml",
                ".harness/milestones.json",
            }:
                continue
            if path.is_file() and not path.is_symlink():
                yield key


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def snapshot(root):
    result = {}
    for name in files(root):
        if name == "docs/STATE.md":
            continue
        with (root / name).open("rb") as f:
            result[name] = hashlib.file_digest(f, "sha256").hexdigest()
    return result


def fingerprint(root):
    return digest(json.dumps(snapshot(root), sort_keys=True))
