"""Shared private bounded diagnostics for isolated assessment workers."""

import base64


def worker_diagnostics(directory, limits, observed):
    """Retain exact bounded stream prefixes, with explicit loss/termination facts."""
    bound = min(64 * 1024, limits.max_output_bytes)
    captured = {
        "capture_limit_bytes_per_stream": bound,
        "process_started": observed.get("started", False),
        "process_returncode": observed.get("returncode"),
        "termination": observed.get("failure"),
    }
    for name in ("stdout", "stderr"):
        path = directory / (name + ".log")
        size = path.stat().st_size
        with path.open("rb") as source:
            data = source.read(bound)
        captured[name] = {
            "total_bytes": size,
            "retained_bytes": len(data),
            "truncated": size > len(data),
            "base64": base64.b64encode(data).decode("ascii"),
            "text": data.decode("utf-8", errors="replace"),
            "text_encoding": "utf-8",
            "text_errors": "replace",
        }
    return captured
