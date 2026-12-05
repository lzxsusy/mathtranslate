import io, os, tarfile, zipfile, urllib.request, pathlib

root = pathlib.Path(os.path.expandvars(r"%APPDATA%\MiKTeX\tex"))
URLS = [
    "https://mirrors.hit.edu.cn/CTAN/fonts/psfonts/urwvf.zip",
    "https://mirrors.tuna.tsinghua.edu.cn/CTAN/fonts/psfonts/urwvf.zip",
]
data = None
for u in URLS:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "curl/8"})
        data = urllib.request.urlopen(req, timeout=600).read()
        print("ok", u, len(data))
        break
    except Exception as e:
        print("fail", u, e)
if data is None:
    raise SystemExit("no data")

n = 0
with zipfile.ZipFile(io.BytesIO(data)) as zf:
    for name in zf.namelist():
        b = os.path.basename(name)
        if name.endswith("/"):
            continue
        if name.endswith(".tfm"):
            t = root / "fonts" / "tfm" / "urw"
        elif name.endswith(".vf"):
            t = root / "fonts" / "vf" / "urw"
        elif name.endswith(".pfa") or name.endswith(".pfb"):
            t = root / "fonts" / "type1" / "urw"
        elif name.endswith(".afm"):
            t = root / "fonts" / "afm" / "urw"
        else:
            continue
        t = t / b
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_bytes(zf.read(name))
        n += 1
print("extracted", n)
print(sorted(p.name for p in (root / "fonts" / "tfm" / "urw").glob("zpl*")))
print(sorted(p.name for p in (root / "fonts" / "type1" / "urw").glob("zpl*"))[:5])
