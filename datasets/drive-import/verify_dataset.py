#!/usr/bin/env python3
"""Verify all dataset sources and optionally reconstruct split originals."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--restore", type=Path, help="Output directory for split original files")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    rows = 0
    for rec in manifest["records"]:
        if rec.get("original_parts"):
            combined = hashlib.sha256()
            size = 0
            target = args.restore / rec["reconstructed_path"] if args.restore else None
            if target:
                target.parent.mkdir(parents=True, exist_ok=True)
            for idx, part in enumerate(rec["original_parts"]):
                path = ROOT / part["path"]
                assert digest(path) == part["sha256"], part["path"]
                assert path.stat().st_size == part["size_bytes"], part["path"]
                with path.open("rb") as inp:
                    with target.open("wb" if idx == 0 else "ab") if target else open("/dev/null", "wb") as out:
                        for block in iter(lambda: inp.read(1024 * 1024), b""):
                            combined.update(block)
                            size += len(block)
                            if target:
                                out.write(block)
            assert combined.hexdigest() == rec["sha256"], rec["record_id"]
            assert size == rec["download_size_bytes"], rec["record_id"]
        else:
            path = ROOT / rec["original_path"]
            assert path.stat().st_size == rec["download_size_bytes"], rec["record_id"]
            assert digest(path) == rec["sha256"], rec["record_id"]
        if rec.get("records_path"):
            count = 0
            with (ROOT / rec["records_path"]).open(encoding="utf-8") as f:
                for line in f:
                    item = json.loads(line)
                    assert item["record_id"] == rec["record_id"]
                    count += 1
            assert count == rec["record_count"], rec["record_id"]
            rows += count
    assert len(manifest["records"]) == manifest["record_count"]
    assert rows == manifest["extracted_record_count"]
    print(f"Verified {len(manifest['records'])} source originals and {rows} extracted records")

if __name__ == "__main__":
    main()
