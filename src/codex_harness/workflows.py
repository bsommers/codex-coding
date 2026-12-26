from pathlib import Path

PROMPTS = Path(__file__).parent / "prompts"


def prompt(name):
    if name not in [p.stem for p in PROMPTS.glob("*.md")]:
        raise ValueError("unknown workflow")
    return (PROMPTS / (name + ".md")).read_text()


def effort(task, options):
    value = options.get("effort", {}).get(
        task,
        {
            "documentation": "low",
            "boilerplate": "low",
            "execution": "medium",
            "planning": "medium",
        }.get(task, "high"),
    )
    if value not in options.get("supported_efforts", ["low", "medium", "high"]):
        raise ValueError(
            "unsupported reasoning effort, configure runner.effort and supported_efforts"
        )
    return value
