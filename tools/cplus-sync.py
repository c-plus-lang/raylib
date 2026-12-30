#!/usr/bin/env python3
"""Synchronize the C plus import module with raylib's public C API."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
for name in ('main.cp', 'api.cp'):
    destination = root / 'src' / 'raylib' / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / 'src' / 'raylib.h', destination)
