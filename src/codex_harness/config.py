import tomllib

from .workspace import safe


def config(root):
    data = tomllib.loads(safe(root, ".harness/config.toml").read_text())
    if not data["project"]["name"] or not data["checks"]:
        raise ValueError("missing project name or checks")
    for c in data["checks"].values():
        cmd = c["command"]
        if (
            not isinstance(cmd, list)
            or not cmd
            or not all(isinstance(v, str) and v for v in cmd)
            or type(c.get("required", True)) is not bool
            or not 0 < c.get("timeout_seconds", 60) <= 1800
        ):
            raise ValueError("invalid check")
    return data
