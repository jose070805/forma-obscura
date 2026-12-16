"""Offline search over a Forma Obscura catalog. Requires Python 3.9+."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

BUILTIN = Path(__file__).resolve().parents[1] / "references"
GROUPS = {"notes": "design_notes", "colors": "colors",
          "fonts": "fonts", "brands": "references", "motion": "motion", "lettering": "lettering"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".tiff", ".tif",
          ".avif", ".bmp", ".svg"}


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()


def local_path(root, rel):
    if not isinstance(rel, str) or not rel.strip():
        raise ValueError("Expected a relative file path")
    # Catalog paths use forward slashes on every platform.
    if "\\" in rel or ":" in rel or rel.startswith("/") or ".." in rel.split("/"):
        raise ValueError("Expected a relative file under the catalog root")
    path = (root / rel).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Preview outside the catalog root")
    return path


def read_catalog(root):
    index = local_path(root, "assets.json")
    data = json.loads(index.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or not any(g in data for g in GROUPS.values()):
        raise ValueError("Expected a catalog with at least one recognized collection")
    for kind, group in GROUPS.items():
        if not isinstance(data.get(group, []), list):
            raise ValueError(f"Expected an array for {group}")
        known = set()
        for x in data.get(group, []):
            if not isinstance(x, dict) or not all(
                isinstance(x.get(k), str) and x[k].strip() for k in ("id", "name")
            ):
                raise ValueError(f"Missing id or name in {group}")
            if x["id"].casefold() in known:
                raise ValueError(f"Repeated ID in {group}: {x['id']}")
            known.add(x["id"].casefold())
            if not isinstance(x.get("tags", []), list):
                raise ValueError("tags must be an array")
            if "preview" in x:
                local_path(root, x["preview"])
            elif "sha256" in x:
                raise ValueError("sha256 requires a preview")
            yield kind, x


def verify(root, rows):
    checked = hashed = 0
    failures = []
    for _, x in rows:
        if "preview" not in x:
            continue
        checked += 1
        path = local_path(root, x["preview"])
        try:
            if not path.is_file():
                failures.append(x["preview"])
            elif "sha256" in x:
                hashed += 1
                if digest(path) != str(x["sha256"]).lower():
                    failures.append(x["preview"])
        except OSError:
            failures.append(x["preview"])
    return dict(entries=len(rows), checked=checked, hashed=hashed, failed=failures)


def additions(root, rows, folder):
    if not folder.is_dir():
        raise ValueError("Supply an existing source folder")
    known = set()
    for _, x in rows:
        if "sha256" in x:
            known.add(str(x["sha256"]).lower())
        elif "preview" in x:
            path = local_path(root, x["preview"])
            if path.is_file():
                known.add(digest(path))
    found, skipped = [], []
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() not in IMAGES or f.is_symlink() or not f.is_file():
            continue
        try:
            if digest(f) not in known:
                found.append(f.name)
        except OSError:
            skipped.append(f.name)
    return dict(unindexed=found, unreadable=skipped)


def score(entry, words):
    names = {entry[k].casefold() for k in ("id", "name")}
    primary = names | {str(s).casefold() for s in entry.get("tags", [])}
    fields = ("category", "observation", "suggested_use", "texture", "test")
    haystack = " ".join(sorted(primary) + [str(entry.get(k, "")) for k in fields]).casefold()
    return (len(names & words), sum(t in haystack for t in words), len(primary & words))


def search(root, rows, args):
    words = {s.strip().casefold() for s in args.terms if s.strip()}
    ranked = [(score(x, words), kind, x) for kind, x in rows
              if not args.kind or kind == args.kind]
    ranked.sort(key=lambda row: row[0], reverse=True)
    hits = [(kind, x) for points, kind, x in ranked if not words or points[1]]
    results = []
    for kind, x in hits[:args.limit]:
        fields = ("id", "name", "tags", "observation", "suggested_use", "test")
        item = {k: x[k] for k in fields if k in x}
        item["kind"] = kind
        if "preview" in x:
            item["preview"] = str(local_path(root, x["preview"]))
        if "stops" in x:
            item["hex"] = [s["hex"] for s in x["stops"]]
        results.append(item)
    return dict(matches=len(hits), results=results)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("terms", nargs="*")
    p.add_argument("-k", "--kind", choices=tuple(GROUPS))
    p.add_argument("-n", "--limit", type=int, default=5)
    p.add_argument("--root", type=Path, default=os.getenv("FORMA_OBSCURA_LIBRARY") or BUILTIN)
    p.add_argument("--source", type=Path, help="Top-level image folder for --new")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check preview files and optional SHA-256")
    mode.add_argument("--new", action="store_true", help="Find unindexed images in --source by content")
    a = p.parse_args()
    if a.limit < 1:
        p.error("limit must be positive")
    if a.new != bool(a.source):
        p.error("use --new and --source together")
    root = a.root.expanduser().resolve()
    rows = list(read_catalog(root))
    if a.check:
        result = verify(root, rows)
    elif a.new:
        result = additions(root, rows, a.source.expanduser().resolve())
    else:
        result = search(root, rows, a)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result.get("failed") or result.get("unreadable")))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        sys.exit(f"Catalog error: {exc}")
