"""Separate bundled resources from writable client data on macOS."""
from __future__ import annotations

import json
import os
from pathlib import Path

from maapetit.paths import app_root


def data_directory(root: Path) -> Path:
    configured = os.environ.get("MAAPETIT_DATA_DIR")
    if configured:
        return Path(configured).expanduser()
    # A standalone invocation from a .app follows the desktop client's data
    # location too. Source checkouts and Windows packages remain portable.
    if any(parent.suffix == ".app" for parent in root.parents):
        return Path.home()/"Library/Application Support/MXU"
    return root


def sanitize_project_name(name: str) -> str:
    return "".join("_" if c in "/\\.:" else c for c in name)


def interface_project_name(base_dir: Path | None = None) -> str:
    target = (base_dir if base_dir is not None else app_root()) / "interface.json"
    try:
        raw: object = json.loads(target.read_text(encoding="utf-8-sig"))
        if isinstance(raw, dict):
            name: object = raw.get("name")
            if isinstance(name, str) and name.strip():
                return name.strip()
    except (OSError, ValueError):
        pass
    return "MaaPetit"


def mxu_config_filename(base_dir: Path | None = None) -> str:
    return f"mxu-{sanitize_project_name(interface_project_name(base_dir))}.json"


def resolve_mxu_config_path(data_dir: Path, base_dir: Path | None = None) -> Path:
    if base_dir is not None and (base_dir / "interface.json").is_file():
        filename = mxu_config_filename(base_dir)
    elif (data_dir / "interface.json").is_file():
        filename = mxu_config_filename(data_dir)
    elif base_dir is not None:
        filename = "mxu-MaaPetit.json"
    else:
        filename = mxu_config_filename(app_root())
    primary = data_dir / "config" / filename
    if primary.is_file() or filename == "mxu-MaaPetit.json":
        return primary
    legacy = data_dir / "config" / "mxu-MaaPetit.json"
    return legacy if legacy.is_file() else primary


def cache_path(*parts: str) -> Path:
    """Where the program keeps what it can make or download again. It can lie outside the program's folder, so it is looked
    up when it is needed."""
    return data_directory(app_root()).joinpath("cache", *parts)
