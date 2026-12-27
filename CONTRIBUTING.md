# Contributing

Start from the [project index](docs/INDEX.md). Discuss contract or policy changes first. Use a separate branch and a Python 3.11+ virtual environment.

```sh
uv venv
uv pip install -e '.[dev]'
make doctor
make verify
```

Add a failing case before a fix. Update examples, relevant prompts and documentation together. Include acceptance evidence, limitations and recovery steps in the pull request. Keep credentials, transcripts and run records private. See the [security policy](SECURITY.md).
