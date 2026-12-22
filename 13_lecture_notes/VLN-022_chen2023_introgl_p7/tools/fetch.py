"""Download the PACM course video into this entry's ignored _local/media/.

The URL is discoverable on the public course page; only the selected upload
(2023-10-26, queue V20 / seventh upload) is fetched. Supports resuming a partial
file with HTTP Range. Uses the Python standard library only.
"""
import os
import sys
import time
import urllib.error
import urllib.request

import paths

BASE = "https://archive.ymsc.tsinghua.edu.cn/ftp/lecture/Introduction_to_Geometric_Langlands_Theory/"
URL = os.environ.get("VLN_URL", BASE + "2023.10.26.mp4")
DEFAULT_BYTES = 294016309


def main():
    dst = paths.VIDEO
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    have = os.path.getsize(dst) if os.path.exists(dst) else 0
    for attempt in range(8):
        headers = {"User-Agent": "Mozilla/5.0"}
        if have:
            headers["Range"] = "bytes=%d-" % have
        req = urllib.request.Request(URL, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                if have and r.status != 206:
                    raise SystemExit("server ignored Range; refusing to corrupt partial file")
                remaining = int(r.headers.get("Content-Length", 0))
                total = remaining + have if remaining else (DEFAULT_BYTES if not have else have)
                mode = "ab" if have else "wb"
                with open(dst, mode) as f:
                    while True:
                        chunk = r.read(1024 * 1024)
                        if not chunk:
                            break
                        f.write(chunk)
                        have += len(chunk)
                        if have // (32 * 1024 * 1024) != (have - len(chunk)) // (32 * 1024 * 1024):
                            print("%.1f / %.1f MiB" % (have / 1048576, total / 1048576), flush=True)
            if total and have >= total:
                break
            print("short read: %d / %d bytes; resuming" % (have, total), flush=True)
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            print("network error at %d bytes: %r; retry %d" % (have, e, attempt + 1), flush=True)
            time.sleep(3)
    if total and os.path.getsize(dst) != total:
        raise SystemExit("incomplete download: %d / %d bytes" % (os.path.getsize(dst), total))
    print("DONE %d bytes -> %s" % (os.path.getsize(dst), dst))


if __name__ == "__main__":
    main()
