"""
Sabine Frida Plugin — Dynamic instrumentation.
Implements the SabineToolPlugin protocol.
Signed: SmokerGreenOG
"""
import os
from pathlib import Path

from sabine_tool_api import (
    ToolMetadata, ToolRequest, ToolResult, ToolStatus,
    ExternalDependency, InstallationMode, SabineToolPlugin,
)

from sabine_frida.wrapper import _find_frida

_FRIDA_DEP = ExternalDependency(
    dependency_id="frida",
    display_name="Frida Dynamic Instrumentation",
    executable_names=("frida", "frida.exe"),
    environment_variables=("SABINE_FRIDA_PATH",),
    supported_versions=">=16.0.0",
    installation_mode=InstallationMode.MANAGED_BINARY,
    official_sources=("https://github.com/frida/frida/releases",),
)

METADATA = ToolMetadata(
    tool_id="frida",
    display_name="Frida Dynamic Instrumentation",
    plugin_version="1.0.0",
    operations=("list_devices", "list_processes", "list_apps", "version"),
    supported_platforms=("windows", "linux", "macos"),
    requires_network=False,
    executes_external_code=True,
    dependencies=(_FRIDA_DEP,),
)


def probe() -> ToolStatus:
    """Check whether frida is available."""
    try:
        frida = _find_frida()
        return ToolStatus(
            dependency_id="frida",
            available=True,
            path=Path(frida),
            version=None,
            supported=True,
        )
    except RuntimeError:
        return ToolStatus(
            dependency_id="frida",
            available=False,
            reason="Frida not found. Set SABINE_FRIDA_PATH or install: uv tool install frida-tools",
        )


def execute(request: ToolRequest) -> ToolResult:
    """Dispatch an operation to the appropriate handler."""
    status = probe()
    if not status.available:
        return ToolResult(
            success=False, tool_id="frida", operation=request.operation,
            error_code="TOOL_UNAVAILABLE",
            error_message=status.reason or "Frida not available",
        )

    if request.operation == "list_devices":
        return _list_devices(request)
    elif request.operation == "list_processes":
        return _list_processes(request)
    elif request.operation == "list_apps":
        return _list_apps(request)
    elif request.operation == "version":
        return _get_version()
    return ToolResult(
        success=False, tool_id="frida", operation=request.operation,
        error_code="UNKNOWN_OPERATION",
        error_message=f"Unknown operation: {request.operation}",
    )


def _list_devices(request: ToolRequest) -> ToolResult:
    from sabine_frida.wrapper import list_devices as frida_list_devices
    try:
        devices = frida_list_devices()
        return ToolResult(
            success=True, tool_id="frida", operation="list_devices",
            data={"devices": devices, "count": len(devices)},
        )
    except Exception as e:
        return ToolResult(
            success=False, tool_id="frida", operation="list_devices",
            error_code="EXECUTION_ERROR", error_message=str(e),
        )


def _list_processes(request: ToolRequest) -> ToolResult:
    from sabine_frida.wrapper import list_processes as frida_list_processes
    device = request.arguments.get("device", "usb")
    try:
        processes = frida_list_processes(device=device)
        return ToolResult(
            success=True, tool_id="frida", operation="list_processes",
            data={"device": device, "processes": processes, "count": len(processes)},
        )
    except Exception as e:
        return ToolResult(
            success=False, tool_id="frida", operation="list_processes",
            error_code="EXECUTION_ERROR", error_message=str(e),
        )


def _list_apps(request: ToolRequest) -> ToolResult:
    from sabine_frida.wrapper import list_apps as frida_list_apps
    device = request.arguments.get("device", "usb")
    try:
        apps = frida_list_apps(device=device)
        return ToolResult(
            success=True, tool_id="frida", operation="list_apps",
            data={"device": device, "apps": apps, "count": len(apps)},
        )
    except Exception as e:
        return ToolResult(
            success=False, tool_id="frida", operation="list_apps",
            error_code="EXECUTION_ERROR", error_message=str(e),
        )


def _get_version() -> ToolResult:
    from sabine_frida.wrapper import version as frida_version
    try:
        return ToolResult(
            success=True, tool_id="frida", operation="version",
            data={"version": frida_version()},
        )
    except Exception as e:
        return ToolResult(
            success=False, tool_id="frida", operation="version",
            error_code="EXECUTION_ERROR", error_message=str(e),
        )


def cancel(request_id: str) -> bool:
    return False


def cleanup() -> None:
    pass


# ─── Plugin class (entry-point factory) ───

class FridaPlugin:
    """SabineToolPlugin implementation for Frida dynamic instrumentation."""

    metadata: ToolMetadata = METADATA

    def probe(self) -> ToolStatus:
        return probe()

    def execute(self, request: ToolRequest) -> ToolResult:
        return execute(request)

    def cancel(self, request_id: str) -> bool:
        return cancel(request_id)

    def cleanup(self) -> None:
        cleanup()


def create_plugin() -> FridaPlugin:
    """Entry-point factory. Returns a configured FridaPlugin instance."""
    return FridaPlugin()
