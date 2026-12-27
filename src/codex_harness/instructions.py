import os
from pathlib import Path

from .workspace import safe


def discover(root, folder=".", settings=None, personal=False):
    options = settings or {}
    root = root.resolve()
    target = (root / folder).resolve()
    parts = target.relative_to(root).parts
    if target.exists() and not target.is_dir():
        raise ValueError("missing instruction directory")
    dirs = [root]
    for part in parts:
        dirs.append(dirs[-1] / part)
    if personal:
        dirs.insert(0, Path(os.getenv("CODEX_HOME", Path.home() / ".codex")))
    result = {}
    for d in dirs:
        if not d.exists():
            continue
        for n in [
            "AGENTS.override.md",
            "AGENTS.md",
            *options.get("project_doc_fallback_filenames", []),
        ]:
            if Path(n).name != n:
                raise ValueError("fallback must be a filename")
            p = safe(d, n)
            if p.exists() and (body := p.read_text()).strip():
                result[
                    str(p.relative_to(root)) if p.is_relative_to(root) else "~/" + n
                ] = body
                break
    if sum(len(x.encode()) for x in result.values()) > options.get(
        "project_doc_max_bytes", 32768
    ):
        raise ValueError(
            "instruction budget exceeded, shorten files or adjust project_doc_max_bytes"
        )
    return result
