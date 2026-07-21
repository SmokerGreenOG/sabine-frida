"""
Sabine Frida — Dynamic instrumentation
========================================
Wraps frida CLI. Install via: uv tool install frida-tools
"""

import subprocess
import shutil
import os
from pathlib import Path

def _find_frida() -> str:
    """Find frida executable via PATH, configured path, or managed install."""
    import os, sys
    if p := os.environ.get("SABINE_FRIDA_PATH"):
        return p
    # Platform-aware executable name
    exe_name = "frida.exe" if sys.platform == "win32" else "frida"
    if exe := shutil.which(exe_name):
        return exe
    if exe := shutil.which("frida"):
        return exe
    # Managed: ~/.sabine/tools/frida/ (cross-platform)
    managed = Path.home() / ".sabine" / "tools" / "frida" / exe_name
    if managed.exists():
        return str(managed)
    raise RuntimeError("frida not found. Install: uv tool install frida-tools")


def list_devices() -> list:
    """List connected devices (USB + emulators)."""
    r = subprocess.run([_find_frida(), "-D"], capture_output=True, text=True, timeout=10)
    return [d.strip() for d in r.stdout.strip().split("\n") if d.strip()]


def list_processes(device: str = "usb") -> list:
    """List running processes on a device."""
    r = subprocess.run(
        [_find_frida(), "-D", device, "-R"],
        capture_output=True, text=True, timeout=10
    )
    return r.stdout.strip().split("\n")


def list_apps(device: str = "usb") -> list:
    """List installed applications."""
    r = subprocess.run(
        [_find_frida(), "ls-apps", "-D", device],
        capture_output=True, text=True, timeout=15
    )
    return [a.strip() for a in r.stdout.strip().split("\n") if a.strip()]


def version() -> str:
    r = subprocess.run([_find_frida(), "--version"], capture_output=True, text=True)
    return r.stdout.strip()
