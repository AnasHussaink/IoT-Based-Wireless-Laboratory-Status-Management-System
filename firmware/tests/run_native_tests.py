from pathlib import Path
import subprocess
import tempfile
root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    target = Path(tmp) / "native_tests"
    subprocess.run(["g++", "-std=c++11", "-Wall", "-Wextra", "-Werror",
                    "-Iinclude", "src/StatusProtocol.cpp", "src/StatusTracker.cpp",
                    "tests/native_tests.cpp", "-o", str(target)], cwd=root, check=True)
    subprocess.run([str(target)], check=True)
