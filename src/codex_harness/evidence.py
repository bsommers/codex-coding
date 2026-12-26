import time

from .workspace import read, save


def record(root, results, category="evidence"):
    name = f"{category}/{time.time_ns()}.json"
    save(root, name, results)
    return name


def current(root, entry, stamp, checks):
    name = entry.get("evidence", "")
    if not name.startswith("evidence/"):
        return False
    data = read(root, name, {})
    return (
        data.get("fingerprint") == stamp
        and data.get("passed") is True
        and all(data["results"].get(c, {}).get("exit") == 0 for c in checks)
    )
