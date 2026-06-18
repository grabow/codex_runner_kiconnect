#!/usr/bin/env python3
"""Configure Codex CLI for the KI:Connect NRW profile.

This script is intended for students. It creates or updates:

  ~/.codex/config.toml
  ~/.codex/ki_con1.config.toml

Then it can optionally launch:

  codex -p ki_con1
"""

from __future__ import annotations

import argparse
import getpass
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


BASE_URL = "https://chat.kiconnect.nrw/api/v1"
DEFAULT_PROFILE = "ki_con1"
DEFAULT_MODEL = "Grabowski_Tester_Completion"


def toml_quote(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def prompt_for_key(use_gui: bool) -> str:
    if use_gui:
        try:
            import tkinter as tk
            from tkinter import simpledialog

            root = tk.Tk()
            root.withdraw()
            key = simpledialog.askstring(
                "Codex KI:Connect setup",
                "Paste your KI:Connect API key:",
                show="*",
                parent=root,
            )
            root.destroy()
            if key:
                return key.strip()
        except Exception:
            pass

    return getpass.getpass("KI:Connect API key: ").strip()


def prompt_for_model(default_model: str, use_gui: bool) -> str:
    if use_gui:
        try:
            import tkinter as tk
            from tkinter import simpledialog

            root = tk.Tk()
            root.withdraw()
            model = simpledialog.askstring(
                "Codex KI:Connect setup",
                "Model ID:",
                initialvalue=default_model,
                parent=root,
            )
            root.destroy()
            if model:
                return model.strip()
        except Exception:
            pass

    model = input(f"Model ID [{default_model}]: ").strip()
    return model or default_model


def backup_file(path: Path) -> None:
    if not path.exists():
        return

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = path.with_name(f"{path.name}.bak-{timestamp}")
    shutil.copy2(path, backup)
    print(f"Backup written: {backup}")


def replace_table(text: str, table_name: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(?ms)^\[{re.escape(table_name)}\]\n.*?(?=^\[|\Z)"
    )

    if pattern.search(text):
        return pattern.sub(replacement.rstrip() + "\n\n", text)

    if text and not text.endswith("\n"):
        text += "\n"
    return text + "\n" + replacement.rstrip() + "\n"


def write_base_config(codex_home: Path, key: str) -> None:
    config_path = codex_home / "config.toml"
    codex_home.mkdir(parents=True, exist_ok=True)

    text = config_path.read_text(encoding="utf-8") if config_path.exists() else ""
    provider_block = f"""[model_providers.ki_con1]
name = "ki_con1"
base_url = "{BASE_URL}"
experimental_bearer_token = {toml_quote(key)}
wire_api = "responses"
fallback_chat = true
fallback_chat_path = "/chat/completions"
"""

    updated = replace_table(text, "model_providers.ki_con1", provider_block)

    if updated != text:
        backup_file(config_path)
        config_path.write_text(updated, encoding="utf-8")
        print(f"Updated: {config_path}")
    else:
        print(f"No changes needed: {config_path}")


def write_profile(codex_home: Path, profile: str, model: str) -> Path:
    profile_path = codex_home / f"{profile}.config.toml"
    profile_text = f"""model_provider = "ki_con1"
model = {toml_quote(model)}
model_reasoning_effort = "high"
"""

    old = profile_path.read_text(encoding="utf-8") if profile_path.exists() else ""
    if old != profile_text:
        backup_file(profile_path)
        profile_path.write_text(profile_text, encoding="utf-8")
        print(f"Updated: {profile_path}")
    else:
        print(f"No changes needed: {profile_path}")

    return profile_path


def launch_codex(profile: str) -> int:
    codex = shutil.which("codex")
    if not codex:
        print("Codex CLI was not found in PATH. Start it later with:")
        print(f"  codex -p {profile}")
        return 0

    print(f"Starting: codex -p {profile}")
    return subprocess.call([codex, "-p", profile])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Configure Codex CLI for KI:Connect NRW."
    )
    parser.add_argument(
        "--codex-home",
        default=None,
        help="Codex home directory. Defaults to CODEX_HOME or ~/.codex.",
    )
    parser.add_argument(
        "--profile",
        default=DEFAULT_PROFILE,
        help=f"Profile name to create. Default: {DEFAULT_PROFILE}",
    )
    parser.add_argument(
        "--model",
        default=None,
        help=f"Model ID to use. If omitted, the script asks. Default suggestion: {DEFAULT_MODEL}",
    )
    parser.add_argument(
        "--key",
        default=None,
        help="API key. If omitted, the script asks for it.",
    )
    parser.add_argument(
        "--no-gui",
        action="store_true",
        help="Ask for the key in the terminal instead of a small GUI dialog.",
    )
    parser.add_argument(
        "--no-launch",
        action="store_true",
        help="Only write the config files; do not start Codex.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.codex_home:
        codex_home = Path(args.codex_home).expanduser()
    else:
        import os

        codex_home = Path(os.environ.get("CODEX_HOME", "~/.codex")).expanduser()

    key = (args.key or "").strip()
    if not key:
        key = prompt_for_key(use_gui=not args.no_gui)

    if not key:
        print("No API key entered. Aborting.", file=sys.stderr)
        return 2

    model = (args.model or "").strip()
    if not model:
        model = prompt_for_model(DEFAULT_MODEL, use_gui=not args.no_gui)

    if not model:
        print("No model entered. Aborting.", file=sys.stderr)
        return 2

    write_base_config(codex_home, key)
    write_profile(codex_home, args.profile, model)

    print()
    print("Setup complete.")
    print(f"Profile command: codex -p {args.profile}")

    if args.no_launch:
        return 0

    return launch_codex(args.profile)


if __name__ == "__main__":
    raise SystemExit(main())
