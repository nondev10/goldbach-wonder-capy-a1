#!/usr/bin/env python3
"""Resilient parallel downloader for the Lean toolchain (Windows zip).

Splits the remote file into N ranges, downloads each with resume + retries,
then assembles and validates the zip.  Designed for a flaky, slow proxy.

Usage: python dl_toolchain.py OUT_PATH [NCHUNK]
"""
import os
import sys
import threading
import time
import urllib.request
import zipfile

URL = ("https://gh-proxy.com/https://github.com/leanprover/lean4/releases/download/"
       "v4.38.0-rc1/lean-4.38.0-rc1-windows.zip")
TOTAL = 1030997672

def size(p):
    try:
        return os.path.getsize(p)
    except OSError:
        return 0

def fetch_range(url, start, end, path, log):
    """Download [start, end] into `path`, resuming whatever is already there."""
    want = end - start + 1
    attempt = 0
    while size(path) < want and attempt < 200:
        attempt += 1
        have = size(path)
        req = urllib.request.Request(url, headers={"Range": f"bytes={start+have}-{end}"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                chunk = r.read(1 << 20)
                while chunk:
                    with open(path, "ab") as f:
                        f.write(chunk)
                    chunk = r.read(1 << 20)
        except Exception as e:  # noqa: BLE001 - proxy drops connections routinely
            log.append(f"{os.path.basename(path)} attempt {attempt}: {type(e).__name__}")
            time.sleep(3)

def main():
    out = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    lo = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    hi = int(sys.argv[4]) if len(sys.argv) > 4 else TOTAL
    d = out + ".chunks"
    os.makedirs(d, exist_ok=True)
    span = hi - lo
    TOTAL_SAVE = TOTAL
    step = (span + n - 1) // n
    log = []
    threads = []
    for i in range(n):
        s = lo + i * step
        e = min(s + step - 1, hi - 1)
        if s > e:
            break
        p = os.path.join(d, f"c{i:02d}.bin")
        t = threading.Thread(target=fetch_range, args=(URL, s, e, p, log), daemon=True)
        t.start()
        threads.append(t)
        time.sleep(1.0)
    last = 0
    while any(t.is_alive() for t in threads):
        time.sleep(20)
        done = sum(size(os.path.join(d, f"c{i:02d}.bin")) for i in range(n))
        rate = (done - last) / 20.0
        last = done
        print(f"{done/1e6:7.1f} / {span/1e6:.0f} MB  ({rate/1024:.0f} KB/s)", flush=True)
    with open(out, "wb") as f:
        for i in range(n):
            p = os.path.join(d, f"c{i:02d}.bin")
            with open(p, "rb") as g:
                while True:
                    b = g.read(1 << 22)
                    if not b:
                        break
                    f.write(b)
    print("assembled", size(out), "bytes", flush=True)
    if os.environ.get("SKIP_ZIP_CHECK"):
        return
    with zipfile.ZipFile(out) as z:
        bad = z.testzip()
        print("zip ok" if bad is None else f"zip CORRUPT at {bad}", flush=True)
        print("entries:", len(z.namelist()), flush=True)
    if log:
        print("retries:", len(log), flush=True)

if __name__ == "__main__":
    main()
