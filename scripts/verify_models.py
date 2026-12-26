#!/usr/bin/env python3
"""按 models.manifest.json 检查模型文件是否存在、大小是否一致；可选核 SHA256。

用法:
  python3 scripts/verify_models.py
  python3 scripts/verify_models.py --root /Users/jenny/dev/ComfyUI-Models --sha
"""
import argparse, hashlib, json, os, sys
from pathlib import Path

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    here = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.expanduser("~/dev/ComfyUI-Models"))
    ap.add_argument("--sha", action="store_true", help="重新计算并核对 SHA256（很慢）")
    args = ap.parse_args()
    m = json.loads((here / "models.manifest.json").read_text())
    bad = 0
    for item in m["models"]:
        p = Path(args.root) / item["path"]
        if not p.is_file():
            print("MISSING", item["path"]); bad += 1; continue
        size = p.stat().st_size
        if size != item["bytes"]:
            print("SIZE", item["path"], size, "!=", item["bytes"]); bad += 1; continue
        if args.sha and sha256(p) != item["sha256"]:
            print("SHA256", item["path"]); bad += 1
    print(f"{len(m['models']) - bad}/{len(m['models'])} OK, {bad} problem(s)")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
