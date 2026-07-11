import subprocess
import sys
import time

init = (
    b'{"jsonrpc":"2.0","id":1,"method":"initialize",'
    b'"params":{"protocolVersion":"2024-11-05","capabilities":{},'
    b'"clientInfo":{"name":"test","version":"1.0"}}}\n'
)

proc = subprocess.Popen(
    [sys.executable, "-u", "mathserver.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=r"e:\AgenticAiWorkSpace\mcpdemolangchain",
)
proc.stdin.write(init)
proc.stdin.flush()
time.sleep(2)
proc.stdin.close()
stdout, stderr = proc.communicate(timeout=5)
print("returncode:", proc.returncode)
print("stdout:", stdout.decode("utf-8", errors="replace"))
print("stderr:", stderr.decode("utf-8", errors="replace"))
