#!/usr/bin/env python3
"""Exercise the C plus raylib package with a small C ABI test library."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent.parent
cppm = root.parent / 'cppm' / 'cppm'
for module in ('main.cp', 'api.cp'):
    assert (root / 'src/raylib' / module).read_bytes() == (root / 'src/raylib.h').read_bytes(), \
        'run python3 tools/cplus-sync.py'

with tempfile.TemporaryDirectory(prefix='raylib-cplus-') as temp:
    base = Path(temp)
    package = base / 'cache/raylib/6.5.0-dev'
    (package / 'src/raylib').mkdir(parents=True)
    for name in ('package.toml', 'src/raylib.h', 'src/raylib/main.cp', 'src/raylib/api.cp'):
        shutil.copyfile(root / name, package / name)
    stub = base / 'stub.c'
    stub.write_text('#include "raylib.h"\n'
                    'Color GetColor(unsigned int value) { return (Color){255, 0, 0, 255}; }\n'
                    'int GetRandomValue(int min, int max) { return min; }\n')
    obj = base / 'stub.o'
    subprocess.run(['cc', '-I' + str(package / 'src'), '-c', str(stub), '-o', str(obj)], check=True)
    subprocess.run(['ar', 'rcs', str(package / 'src/libraylib.a'), str(obj)], check=True)
    project = base / 'project'
    project.mkdir()
    (project / 'package.toml').write_text(
        '[package]\nname="demo"\nversion="1.0.0"\n'
        '[dependencies]\nraylib="6.5.0-dev"\n[build]\nsources=["main.cp"]\n')
    (project / 'main.cp').write_text(
        '#import <raylib/api>\n'
        'int main(void) { api:Color c = api:GetColor(0xff0000ff); '
        'return c.r == 255 && api:GetRandomValue(1, 1) == 1 ? 0 : 1; }\n')
    env = dict(os.environ, CPPM_ARCHIVE=str(base / 'cache'))
    subprocess.run([str(cppm), 'run'], cwd=project, env=env, check=True)
    (project / 'main.cp').write_text(
        '#import <raylib>\n'
        'int main(void) { Color c = GetColor(0xff0000ff); '
        'return c.r == 255 && GetRandomValue(1, 1) == 1 ? 0 : 1; }\n')
    subprocess.run([str(cppm), 'run'], cwd=project, env=env, check=True)
print('C plus raylib package test passed')
