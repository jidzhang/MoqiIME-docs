# Dump several candidate pages for a key string, live daemon or clean state.
# Usage: python probe-pages.py live|clean "key1,key2" [pages]
import argparse
import getpass
import importlib.util as _ilu
import os
import shutil
import subprocess
import sys
import time
import uuid

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

W = os.path.dirname(os.path.abspath(__file__))
_spec = _ilu.spec_from_file_location(
    "eval_product", os.path.join(W, "eval-product.py"))
_ep = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_ep)

parser = argparse.ArgumentParser(description="Dump candidate pages per key.")
parser.add_argument("mode", choices=("live", "clean"))
parser.add_argument("keys", help='key sequence, e.g. "xunannan,xu\'nan\'nan"')
parser.add_argument("pages", nargs="?", type=int, default=4)
args = parser.parse_args()

queries = [q.strip() for q in args.keys.split(",") if q.strip()]
if not queries:
    sys.exit("no queries in %r" % args.keys)
for q in queries:
    if not all(("a" <= ch <= "z" or "A" <= ch <= "Z" or ch == "'") for ch in q):
        sys.exit("bad query %r: keys must be letters or apostrophes" % q)
if args.pages < 1:
    sys.exit("pages must be >= 1")

proc = None
client = None
if args.mode == "live":
    client = _ep.PipeClient("\\\\.\\pipe\\%s\\MoqiIM\\Launcher.1" % getpass.getuser())
else:
    tag = "pages-probe"
    scratch = os.path.join(W, "users", "prodstack-" + tag)
    shutil.rmtree(scratch, ignore_errors=True)
    os.makedirs(scratch)
    pipe = "\\\\.\\pipe\\%s\\MoqiIM\\EvalProduct.%s" % (getpass.getuser(), tag)
    env = dict(os.environ)
    env["MOQI_SERVE_PIPE"] = pipe
    env["MOQI_SERVE_MUTEX"] = "MoqiEvalProductMutex." + tag
    env["MOQI_USER_DATA_DIR"] = scratch
    proc = subprocess.Popen([_ep.DAEMON, "--serve"], env=env,
                            creationflags=subprocess.CREATE_NO_WINDOW)
    t0 = time.time()
    while time.time() - t0 < 90:
        try:
            client = _ep.PipeClient(pipe)
            break
        except OSError:
            time.sleep(1)
    if client is None:
        proc.kill()
        sys.exit("pipe not ready")

try:
    client.call("METHOD_INIT", {"guid": str(uuid.uuid4()), "isWindows8Above": True,
                                "isMetroApp": False, "isUiLess": False,
                                "isConsole": False})
    client.call("METHOD_ON_ACTIVATE", {"isKeyboardOpen": True})

    def all_cands():
        return [c for c in client.last_candidates if c]

    for q in queries:
        _ep.esc_key(client)
        for ch in q:
            client.key(ord(ch.upper()), ch)
        seen = list(dict.fromkeys(all_cands()))
        for p in range(args.pages - 1):
            client.key(34, None)  # VK_NEXT
            seen = list(dict.fromkeys(seen + all_cands()))
        print("== %s (%d)" % (q, len(seen)))
        for i in range(0, len(seen), 10):
            print("  %2d: %s" % (i + 1, " | ".join(seen[i:i + 10])))
finally:
    try:
        _ep.esc_key(client)
    except Exception:
        pass
    if proc:
        proc.kill()
