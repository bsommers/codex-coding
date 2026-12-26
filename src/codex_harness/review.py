import re

from .workspace import read, save


def review(root, finding=None, resolve=None):
    data = read(root, "reviews.json", {})
    if finding:
        key = finding["id"]
        if (
            key in data
            or not re.fullmatch("REV-[0-9]{3,}", key)
            or not all(
                finding.get(k)
                for k in ("severity", "evidence", "location", "impact", "remediation")
            )
        ):
            raise ValueError("invalid finding")
        data[key] = dict(finding, status="open")
    if resolve:
        data[resolve]["status"] = "resolved"
    if finding or resolve:
        save(root, "reviews.json", data)
    return data
