"""Build `codex exec` commands. Runs on your `codex login` (ChatGPT plan), no API key."""

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def codex_command(
    prompt: str,
    sandbox: str,
    images: list[Path] | None = None,
    answer_path: Path | None = None,
) -> list[str]:
    """Model and effort come from .env; unset means your ~/.codex/config.toml defaults."""
    command = ["codex", "exec", "--sandbox", sandbox, "--cd", str(REPO_ROOT)]
    if sandbox == "workspace-write":
        # network on: next/font downloads Google Fonts during `npm run build`
        command += ["-c", "sandbox_workspace_write.network_access=true"]
    if model := os.environ.get("CODEX_MODEL"):
        command += ["--model", model]
    if effort := os.environ.get("CODEX_REASONING_EFFORT"):
        command += ["-c", f'model_reasoning_effort="{effort}"']
    if answer_path:
        command += ["--output-last-message", str(answer_path)]
    for image in images or []:
        command += ["--image", str(image)]
    return command + ["--", prompt]  # "--" stops --image from swallowing the prompt
