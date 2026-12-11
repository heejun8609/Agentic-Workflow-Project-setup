"""Create or check a git-blob SHA-1 manifest of analysis baseline files.

Stdlib only (Python 3.9+). Reads files; never modifies the baseline tree.

  python3 baseline.py create --root <dir> --manifest <file> [--note "..."]
  python3 baseline.py check  --root <dir> --manifest <file>
"""
import argparse
import hashlib
import pathlib
import sys

EXCLUDE_NAMES = {".DS_Store"}
EXCLUDE_DIRS = {"__pycache__"}


def blob_hash(path):
    """Same value as `git hash-object <file>` (no filters)."""
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def collect(root):
    files = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if not path.is_file() or path.name in EXCLUDE_NAMES or EXCLUDE_DIRS & set(rel.parts):
            continue
        files[rel.as_posix()] = blob_hash(path)
    return files


def read_manifest(manifest):
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        digest, rel = line.split("\t", 1)
        expected[rel] = digest
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mode", choices=["create", "check"])
    parser.add_argument("--root", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--note", default="")
    parser.add_argument("--force", action="store_true", help="overwrite an existing manifest")
    args = parser.parse_args()

    root = pathlib.Path(args.root)
    manifest = pathlib.Path(args.manifest)
    if not root.is_dir():
        sys.exit(f"root not found: {root}")
    current = collect(root)

    if args.mode == "create":
        if manifest.exists() and not args.force:
            sys.exit(f"manifest already exists: {manifest} (use --force only with user approval)")
        manifest.parent.mkdir(parents=True, exist_ok=True)
        header = [f"# root: {args.root}", f"# files: {len(current)}"]
        if args.note:
            header.append(f"# note: {args.note}")
        body = [f"{digest}\t{rel}" for rel, digest in current.items()]
        manifest.write_text("\n".join(header + body) + "\n", encoding="utf-8")
        print(f"created {manifest}: {len(current)} files")
        return

    expected = read_manifest(manifest)
    changed = sorted(rel for rel in expected if rel in current and current[rel] != expected[rel])
    missing = sorted(set(expected) - set(current))
    added = sorted(set(current) - set(expected))
    for label, items in (("CHANGED", changed), ("MISSING", missing), ("ADDED", added)):
        for rel in items:
            print(f"{label}\t{rel}")
    ok = not (changed or missing or added)
    print(
        f"{'PASS' if ok else 'FAIL'}: expected {len(expected)}, current {len(current)}, "
        f"changed {len(changed)}, missing {len(missing)}, added {len(added)}"
    )
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
