"""Download the PACM course video into this entry's ignored _local/media/.

The URL is discoverable on the public course page; only the selected upload
(2023-10-19, queue V18 / fifth upload) is fetched. Supports resuming a partial
file with HTTP Range. No absolute machine path is stored here.
"""
import os
import sys

import requests

import paths

URL = os.environ.get(
    "VLN_URL",
    "https://archive.ymsc.tsinghua.edu.cn/ftp/lecture/"
    "Introduction_to_Geometric_Langlands_Theory/2023.10.19.mp4",
)


def main():
    dst = paths.VIDEO
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    have = os.path.getsize(dst) if os.path.exists(dst) else 0
    headers = {"Range": "bytes=%d-" % have} if have else {}
    with requests.get(URL, headers=headers, stream=True, timeout=(20, 120)) as r:
        r.raise_for_status()
        if have and r.status_code != 206:
            raise SystemExit("server ignored Range; refusing to corrupt partial file")
        total = int(r.headers.get("Content-Length", 0)) + have
        mode = "ab" if have else "wb"
        with open(dst, mode) as f:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    f.write(chunk)
                    have += len(chunk)
                    if have % (32 * 1024 * 1024) < len(chunk):
                        print("%.1f / %.1f MiB" % (have / 1048576, total / 1048576), flush=True)
    print("DONE %d bytes -> %s" % (os.path.getsize(dst), dst))


if __name__ == "__main__":
    main()
