"""Fetch RAVDESS speech audio and full audio-video clips from Zenodo (CC BY-NC-SA 4.0).

Each archive is checked against the MD5 on the record, unpacked (keeping only the
files used here) and deleted.
"""
import argparse
import hashlib
import json
import urllib.request
import zipfile
from pathlib import Path

RECORD = "https://zenodo.org/api/records/1188976"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/ravdess", type=Path)
    out = ap.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(RECORD, timeout=60) as r:
        files = json.load(r)["files"]
    for f in sorted(files, key=lambda f: f["key"]):
        name = f["key"]
        if not name.startswith(("Audio_Speech", "Video_Speech")):
            continue
        done = out / f".{name}.done"
        if done.exists():
            continue
        archive, digest = out / name, hashlib.md5()
        with urllib.request.urlopen(f["links"]["self"], timeout=120) as r, archive.open("wb") as fh:
            while chunk := r.read(1 << 20):
                fh.write(chunk)
                digest.update(chunk)
        if f"md5:{digest.hexdigest()}" != f["checksum"]:
            raise SystemExit(f"checksum mismatch: {name}")
        keep = "03-01-" if name.startswith("Audio") else "01-01-"  # modality-vocal channel
        with zipfile.ZipFile(archive) as z:
            for member in z.namelist():
                base = Path(member).name
                if base.startswith(keep):  # flat write: archive paths are not trusted
                    (out / base).write_bytes(z.read(member))
        archive.unlink()
        done.touch()
        print(name, flush=True)
    print("done")


if __name__ == "__main__":
    main()
