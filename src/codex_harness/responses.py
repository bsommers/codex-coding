import json
import os
import time
import urllib.error
import urllib.request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(payload):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise ValueError("set OPENAI_API_KEY outside the repository")
    req = urllib.request.Request(
        "https://api.openai.com/v1/responses",
        json.dumps(payload).encode(),
        {"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    for attempt in range(3):
        try:
            with urllib.request.build_opener(
                urllib.request.ProxyHandler({}), NoRedirect
            ).open(req, timeout=45) as r:
                return json.loads(r.read(2000000))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise ValueError(
                    f"API {e.code}: check model, reasoning effort, credentials and tool support"
                ) from None
        except (TimeoutError, urllib.error.URLError):
            pass
        time.sleep(2**attempt)
    raise ValueError("Responses unavailable after retries")


def tool(name, description, fields):
    return dict(
        type="function",
        name=name,
        description=description,
        strict=True,
        parameters=dict(
            type="object",
            properties={k: {"type": "string"} for k in fields},
            required=fields,
            additionalProperties=False,
        ),
    )


TOOLS = [
    tool(
        "replace_file",
        "Propose a complete replacement within the supplied file list",
        ["path", "content"],
    ),
    tool("verify", "Run approved checks", []),
]
