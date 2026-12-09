"""Local hardware inventory; no stress tests, downloads or network calls."""
import argparse
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

def command(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=10)
        return p.stdout.strip() if p.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None

def memory():
    try:
        return {k: int(v.split()[0]) * 1024 for k, v in
                (line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines())
                if k in ("MemTotal", "MemAvailable", "SwapTotal", "SwapFree")}
    except OSError:
        return {}

def inventory(path):
    disk = shutil.disk_usage(path)
    return {
        "schema": 1, "os": platform.system(), "architecture": platform.machine(),
        "logical_cpus": os.cpu_count(),
        "available_cpus": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count(),
        "cpu": command(["lscpu", "-J"]),
        "memory_bytes": memory(),
        "disk_bytes": {"total": disk.total, "free": disk.free},
        "nvidia_gpu_csv": command(["nvidia-smi", "--query-gpu=index,name,memory.total,memory.free,temperature.gpu", "--format=csv,noheader,nounits"]),
        "pci_display": [line for line in (command(["lspci"]) or "").splitlines()
                        if any(x in line.lower() for x in ("vga", "3d controller", "display controller"))],
        "llama_server_available": bool(shutil.which("llama-server")),
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default=".", help="Filesystem to inspect")
    args = parser.parse_args()
    print(json.dumps(inventory(args.path), indent=2))
