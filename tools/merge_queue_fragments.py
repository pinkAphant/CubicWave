"""Merge selected Sand3D queue fragments without duplicate or silent id replacement."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "sand3d" / "queue.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fragments", nargs="+", type=Path)
    parser.add_argument("--print-ids", action="store_true")
    args = parser.parse_args()

    queue = json.loads(QUEUE.read_text())
    if not isinstance(queue, list):
        raise SystemExit("sand3d/queue.json is not a JSON array")
    by_id = {entry["id"]: entry for entry in queue}
    if len(by_id) != len(queue):
        raise SystemExit("sand3d/queue.json already contains duplicate ids")

    additions = []
    for fragment in args.fragments:
        path = fragment if fragment.is_absolute() else ROOT / fragment
        entries = json.loads(path.read_text())
        if not isinstance(entries, list):
            raise SystemExit(f"{path}: fragment is not a JSON array")
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
                raise SystemExit(f"{path}: every entry needs a string id")
            ident = entry["id"]
            if ident in by_id:
                raise SystemExit(f"{path}: duplicate id {ident!r}; refusing to replace an existing entry")
            by_id[ident] = entry
            additions.append(entry)

    if not additions:
        raise SystemExit("no entries to merge")
    queue.extend(additions)
    QUEUE.write_text(json.dumps(queue, indent=1) + "\n")
    ids = ",".join(entry["id"] for entry in additions)
    if args.print_ids:
        print(ids)
    else:
        print(f"merged {len(additions)} new entries into {QUEUE.relative_to(ROOT)}")
        print(ids)


if __name__ == "__main__":
    main()
