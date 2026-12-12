"""已安装冒烟:在仓库外验证真实 wheel 装出来的 codec 可用。

CI 离线安装 wheel 后、于仓库外目录运行;本地安装后也可直接执行::

    python tests/smoke_installed.py
"""

import importlib.metadata as metadata
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from codec import __version__, b64_decode, b64_encode

PACKAGE = "codec"
COMMAND = "codec"
VERSION = "1.0.0"

dist = metadata.distribution(PACKAGE)
assert dist.version == VERSION == __version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item) for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {PACKAGE}, top_levels

entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "codec = codec.cli:main" in entry_points

executable_name = "codec.exe" if os.name == "nt" else "codec"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

# 模拟旧编码控制台(英文 Windows 的 cp1252):中文输出必须是 UTF-8,且不崩溃
env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args):
    """运行并断言成功,返回按 UTF-8 解码的 (stdout, stderr)。"""
    result = subprocess.run(args, env=env, capture_output=True)
    stdout = result.stdout.decode("utf-8")
    stderr = result.stderr.decode("utf-8", errors="replace")
    assert result.returncode == 0, stderr
    return stdout, stderr


def run_raw(*args):
    """运行并返回 CompletedProcess(不要求成功)。"""
    return subprocess.run(args, env=env, capture_output=True)


assert run(sys.executable, "-m", PACKAGE, "--version")[0].strip() == f"{COMMAND} {VERSION}"
assert run(str(executable), "--version")[0].strip() == f"{COMMAND} {VERSION}"
assert COMMAND in run(sys.executable, "-m", PACKAGE, "--help")[0]

assert b64_decode(b64_encode(b"hello")) == b"hello"
assert run(sys.executable, "-m", PACKAGE, "b64", "decode", "aGVsbG8=")[0].strip() == "hello"
result = run_raw(sys.executable, "-m", PACKAGE, "b64", "decode", "Zm9v!")
assert result.returncode == 1
assert "非法字符" in result.stderr.decode("utf-8")
print(f"{COMMAND} installed smoke: OK")
