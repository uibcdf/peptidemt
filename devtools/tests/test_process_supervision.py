"""Real Linux regression for RSS accounting across thread-created children."""

import importlib.util
import os
import queue
import subprocess
import sys
import threading
from pathlib import Path


def resident_bytes(pid):
    return next(
        int(line.split()[1]) * 1024
        for line in Path(f"/proc/{pid}/status").read_text().splitlines()
        if line.startswith("VmRSS:")
    )


def test_rss_includes_child_created_by_secondary_thread():
    path = Path(__file__).resolve().parents[2] / "src/peptidemt/_hydramp_process.py"
    spec = importlib.util.spec_from_file_location("process_supervision", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    children = queue.Queue()

    def launch_child():
        child = subprocess.Popen(
            [
                sys.executable,
                "-B",
                "-c",
                "import time; payload=bytearray(32*1024**2); print('ready',flush=True); time.sleep(60)",
            ],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        children.put(child)
        child.wait()

    thread = threading.Thread(target=launch_child)
    thread.start()
    child = children.get(timeout=5)
    try:
        assert child.stdout.readline().strip() == "ready"
        expected = resident_bytes(os.getpid()) + resident_bytes(child.pid)
        observed = module.tree_rss(os.getpid())
        # Permit small allocator/sampling fluctuations, not a missing 32 MiB child.
        assert observed >= expected - 1024**2
    finally:
        child.terminate()
        child.wait(timeout=5)
        child.stdout.close()
        thread.join(timeout=5)
        assert not thread.is_alive()


def test_requested_stream_files_are_captured_and_count_toward_output_guard(tmp_path):
    from types import SimpleNamespace

    path = Path(__file__).resolve().parents[2] / "src/peptidemt/_hydramp_process.py"
    spec = importlib.util.spec_from_file_location("capture_supervision", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    limits = SimpleNamespace(
        wall_seconds=5,
        threads=1,
        min_available_memory_bytes=1,
        min_free_disk_bytes=1,
        rss_stop_bytes=512 * 1024**2,
        max_output_bytes=4096,
    )
    stdout = tmp_path / "stdout.log"
    stderr = tmp_path / "stderr.log"
    with stdout.open("wb") as out, stderr.open("wb") as err:
        observed = module.supervise(
            [
                sys.executable,
                "-I",
                "-B",
                "-c",
                "import os,time; os.write(2,b'problem\\xff'); os.write(1,b'x'*8192); time.sleep(30)",
            ],
            tmp_path,
            limits,
            stdout=out,
            stderr=err,
        )
    assert observed["started"] is True and observed["failure"] == "output_limit"
    assert stdout.read_bytes() == b"x" * 8192 and stderr.read_bytes() == b"problem\xff"
