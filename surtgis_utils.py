"""Utility functions: binary discovery, subprocess execution."""

import os
import shutil


def find_surtgis_binary():
    """Find the surtgis CLI binary.

    Search order:
    1. SURTGIS_BIN environment variable
    2. System PATH (shutil.which)
    3. ~/.cargo/bin/surtgis (Rust default install location)
    """
    # 1. Environment variable
    env_bin = os.environ.get("SURTGIS_BIN")
    if env_bin and os.path.isfile(env_bin):
        return env_bin

    # 2. System PATH
    which = shutil.which("surtgis")
    if which:
        return which

    # 3. Cargo default
    cargo_bin = os.path.expanduser("~/.cargo/bin/surtgis")
    if os.path.isfile(cargo_bin):
        return cargo_bin

    return None
