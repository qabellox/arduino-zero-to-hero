"""Shared helpers for the portfolio generator (no hardcoded machine paths)."""
import os, hashlib

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def walk(root):
    """Return {relative POSIX path: (size, sha256)} for every file under root."""
    out = {}
    for dp, _, fns in os.walk(root):
        for fn in fns:
            p = os.path.join(dp, fn)
            try:
                out[os.path.relpath(p, root).replace("\\", "/")] = (os.path.getsize(p), sha(p))
            except OSError:
                pass
    return out

def is_library_example(rel):
    return (rel.startswith("libraries/") or "/libraries/" in rel
            or "DHT_sensor_library" in rel)

def user_sketches(files):
    return sorted(r for r in files if r.lower().endswith(".ino") and not is_library_example(r))

def canonical_sketches(files):
    return sorted(r for r in user_sketches(files) if not r.startswith("Arduino/"))
