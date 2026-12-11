from __future__ import annotations

import json
import os
import re
import threading
from datetime import datetime, timezone
from pathlib import Path

TRIAGE_STATES = ("untriaged", "keep", "repair", "regenerate")
PROVENANCE_FIELDS = (
    "category", "stable_id", "family", "archetype_id", "prompt", "dims_mm",
    "joints", "tri_budget", "tier", "placement_class", "room_roles",
    "mount_surface", "reward", "breakdown", "reasons", "tokens", "gen_s",
)
_LOCK = threading.Lock()


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def asset_family(asset_id: str, meta: dict | None = None) -> str:
    meta = meta or {}
    explicit = meta.get("stable_id") or meta.get("family") or meta.get("archetype_id")
    if explicit:
        return str(explicit)
    return re.sub(r"(?:[_-](?:v(?:er|ariant)?\d+|\d+))+$", "", asset_id, flags=re.IGNORECASE)


def make_triage_record(
    asset_id: str,
    state: str,
    reason: str = "",
    *,
    source: str | None = None,
    glb: str | None = None,
    meta: dict | None = None,
    timestamp: str | None = None,
) -> dict:
    if not asset_id or not asset_id.strip():
        raise ValueError("Select an asset before triaging")
    if state not in TRIAGE_STATES:
        raise ValueError(f"Unknown triage state: {state}")
    meta = meta or {}
    return {
        "timestamp": timestamp or utc_timestamp(),
        "asset_id": asset_id.strip(),
        "state": state,
        "reason": (reason or "").strip(),
        "source": source,
        "glb": glb,
        "family": asset_family(asset_id, meta),
        "request": {
            "keep": "library_candidate",
            "repair": "repair_queued",
            "regenerate": "regeneration_queued",
            "untriaged": "triage_cleared",
        }[state],
        "provenance": {key: meta[key] for key in PROVENANCE_FIELDS if key in meta},
    }


def append_triage_records(path: Path, records: list[dict]) -> None:
    if not records:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records)
    with _LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())


def load_triage_records(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    records = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except (TypeError, ValueError):
            continue
        if record.get("asset_id") and record.get("state") in TRIAGE_STATES:
            records.append(record)
    return records


def latest_triage(records: list[dict]) -> dict[str, dict]:
    latest = {}
    for record in records:
        if record.get("asset_id") and record.get("state") in TRIAGE_STATES:
            latest[record["asset_id"]] = record
    return latest


def related_asset_ids(asset_id: str, metadata: dict[str, dict], scope: str = "Same ID family") -> list[str]:
    if asset_id not in metadata:
        return []
    selected = metadata[asset_id]
    if scope == "Same category" and selected.get("category"):
        key = selected["category"]
        related = [pid for pid, meta in metadata.items() if meta.get("category") == key]
    else:
        family = asset_family(asset_id, selected)
        related = [pid for pid, meta in metadata.items() if asset_family(pid, meta) == family]
    return sorted(pid for pid in related if pid != asset_id)


def build_kept_manifest(
    records: list[dict],
    metadata: dict[str, dict],
    sources: dict[str, str | None],
    glbs: dict[str, str | None],
    *,
    exported_at: str | None = None,
) -> dict:
    assets = []
    for asset_id, triage in latest_triage(records).items():
        if triage["state"] != "keep":
            continue
        provenance = dict(triage.get("provenance") or {})
        provenance.update({key: metadata.get(asset_id, {})[key] for key in PROVENANCE_FIELDS if key in metadata.get(asset_id, {})})
        assets.append({
            "asset_id": asset_id,
            "state": "keep",
            "reason": triage.get("reason", ""),
            "triage_timestamp": triage["timestamp"],
            "source": sources.get(asset_id) or triage.get("source"),
            "glb": glbs.get(asset_id) or triage.get("glb"),
            "family": asset_family(asset_id, metadata.get(asset_id, provenance)),
            **provenance,
        })
    assets.sort(key=lambda asset: asset["asset_id"])
    return {
        "schema": "sand3d-human-kept-library-v1",
        "exported_at": exported_at or utc_timestamp(),
        "description": "Human-selected library candidates; not an import or technical-quality gate.",
        "assets": assets,
    }
