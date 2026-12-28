"""Open pipeline.enc with the team code and set up or update the project. Needs only Python 3.11+.

  python unlock.py --setup  "<new empty folder>"      --pin <code>
  python unlock.py --update "<existing project folder>" --pin <code>  [--dry-run]

The code comes from the owner of this repo. It is not stored anywhere in it.
"""
import argparse, hashlib, hmac, io, os, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAGIC = b"NBAPIPE1"
N, R, P = 2 ** 19, 8, 4            # scrypt: slow on purpose, so trying many codes takes long


def _keys(pin, salt):
    k = hashlib.scrypt(pin.strip().encode(), salt=salt, n=N, r=R, p=P, maxmem=2 ** 30, dklen=64)
    return k[:32], k[32:]


def _xor(data, key, salt):
    stream = hashlib.shake_256(key + salt).digest(len(data))
    return (int.from_bytes(data, "big") ^ int.from_bytes(stream, "big")).to_bytes(len(data), "big")


def lock(data, pin):
    salt = os.urandom(32); enc, mac = _keys(pin, salt)
    body = MAGIC + salt + _xor(data, enc, salt)
    return body + hmac.new(mac, body, "sha256").digest()


def unlock(blob, pin):
    """The plain bytes, or None if the code is wrong or the file is damaged."""
    body, tag = blob[:-32], blob[-32:]
    if body[:8] != MAGIC: return None
    salt = body[8:40]; enc, mac = _keys(pin, salt)
    if not hmac.compare_digest(tag, hmac.new(mac, body, "sha256").digest()): return None
    return _xor(body[40:], enc, salt)


def rmtree(p):
    def force(fn, path, _): os.chmod(path, stat.S_IWRITE); fn(path)
    shutil.rmtree(p, onerror=force)


def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--setup"); g.add_argument("--update")
    ap.add_argument("--pin"); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--no-install", action="store_true"); A = ap.parse_args()
    target = Path(A.setup or A.update).resolve()
    if A.setup and target.exists() and any(target.iterdir()): sys.exit(f"STOP: {target} is not empty. For an existing project use --update.")
    if A.update and not (target / "HOOPLYTICS_MASTER_PIPELINE.md").exists(): sys.exit(f"STOP: {target} is not a pipeline folder.")
    if not A.pin: sys.exit("CODE NEEDED: ask the user for the team code, then run this again with --pin <code>.")
    print("Checking the code, this takes a few seconds ...", flush=True)
    data = unlock((HERE / "pipeline.enc").read_bytes(), A.pin)
    if data is None: sys.exit("WRONG CODE. Nothing was opened or changed. Ask the owner of the repo for the right code.")
    if A.setup:
        target.mkdir(parents=True, exist_ok=True); zipfile.ZipFile(io.BytesIO(data)).extractall(target)
        print(f"Opened into {target}\nNext: read AGENTS.md in that folder and continue with section A."); return 0
    tmp = Path(tempfile.mkdtemp(prefix="pipeline_new_"))
    try:
        zipfile.ZipFile(io.BytesIO(data)).extractall(tmp)
        return subprocess.run([sys.executable, str(tmp / "scripts" / "update_project.py"), "--into", str(target), "--from-local", str(tmp)]
                              + ["--dry-run"] * A.dry_run + ["--no-install"] * A.no_install).returncode
    finally:
        rmtree(tmp)


if __name__ == "__main__":
    sys.exit(main())
