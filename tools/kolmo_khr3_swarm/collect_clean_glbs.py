#!/usr/bin/env python3
"""Read-only consolidation & clean-vault builder for D:\\CubicWave (.glb salvage).

Copies (NEVER moves, modifies, or deletes anything in D:\\CubicWave) all clean,
header-verified, unit-scale, v7-passing .glb assets into:
  D:\\AI\\cubicwave_clean_glbs\\
    ├── out_khr_kit/           (14 original Z^3 x C4 lattice kit & interactive doors)
    ├── out_sand3d_modular/    (517 clean KHR-physics unit-scale C12 & prop modules)
    ├── delivery/              (11 SHA-256-unique composite bridge/city/elevator/marina scenes;
    │                           122 byte-identical out_sand3d duplicates recorded as aliases)
    ├── out_sand3d_hf_props/   (1,202 Sandflow-HF KHR-physics props & interactive furniture)
    ├── wishlist_v7_passed/    (859 strict zero-Z-fight v7 passing wishlist GLBs: new >= 0.85,
    │                           preferring renders/wishlist_retry/glb where repaired)
    └── manifest.json          (complete provenance, SHA-256, KHR extension, & 7-domain index)

Usage:
  D:\\CubicWave\\.venv-train-cu128\\Scripts\\python.exe D:\\AI\\kolmo_swarm\\collect_clean_glbs.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import struct
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_SRC = Path("D:/CubicWave")
DEFAULT_DST = Path("D:/AI/cubicwave_clean_glbs")

DOMAINS = (
    "cars_garage",
    "launchers_armory_melee",
    "boats_marina",
    "planes_helis",
    "junk_clutter",
    "foliage_trees",
    "c12_roads_bridges",
)

BOAT_RE = re.compile(
    r"(?:^|_)(?:boat|ship|yacht|canoe|kayak|raft|ferry|tugboat|sailboat|speedboat|catamaran|gondola|barge|dinghy|jetski|pwc|submarine|submersible|anchor|buoy|marina|pier|pontoon|mooring|porthole|shipwheel|helm_wheel|lifeboat|lifebuoy|oar|surfboard|paddleboard|galleon|schooner|trawler|outboard)(?:_|$)|^dock_|_dock_",
    re.I,
)
PLANE_RE = re.compile(
    r"(?:^|_)(?:airplane|aircraft|biplane|triplane|airliner|seaplane|glider|helicopter|heli|chopper|gyrocopter|quadcopter|octocopter|blimp|zepplin|zeppelin|airship|hangar|helipad|windsock|propeller|turboprop|fuselage|cockpit|paraglider|hangglider|uav|arwing)(?:_|$)|^jet_|_jet_fighter|_fighter_jet|_plane(?:_|$)",
    re.I,
)
ARMORY_RE = re.compile(
    r"(?:^|_)(?:armory|melee|weapon|rifle|pistol|revolver|shotgun|smg|carbine|musket|blunderbuss|blaster|cannon|launcher|rpg|bazooka|mortar|turret|ballista|catapult|trebuchet|crossbow|longbow|shortbow|sword|greatsword|longsword|shortsword|broadsword|scimitar|katana|rapier|sabre|saber|dagger|machete|hatchet|battleaxe|halberd|spear|pike|lance|trident|mace|flail|morningstar|warhammer|maul|crowbar|grenade|missile|torpedo|warhead|landmine|dynamite|ammo_crate|ammunition|quiver|shield|buckler|armor_stand|power_armor|gun_rack|weapon_rack|archery_target|firing_target)(?:_|$)",
    re.I,
)
CAR_RE = re.compile(
    r"(?:^|_)(?:sedan|hatchback|minivan|suv|pickup|truck|limo|taxi|cruiser|police_car|ambulance|firetruck|tractor|forklift|bulldozer|excavator|scooter|moped|motorcycle|motorbike|atv|buggy|kart|gokart|chariot|rickshaw|auto_garage|car_battery|car_jack|garage_jack|engine_block|hubcap|spare_wheel|tire_stack|wheel_rim|fuel_tank|jerrycan|gas_pump|roof_rack|muffler|radiator_auto|windshield|odometer|steering_wheel|gearshift|spark_plug|jumper_cable|tow_hitch)(?:_|$)|^(?:car|veh|garage|cart)_|_(?:car|truck|wagon|van|coupe|bus)(?:_|$)",
    re.I,
)
FOLIAGE_RE = re.compile(
    r"(?:^|_)(?:tree|bonsai|sakura|baobab|mangrove|bush|shrub|hedge|fern|palm_planter|planter|flower|rose|tulip|sunflower|orchid|lotus|daisy|bouquet|cactus|succulent|aloe|agave|ivy|vine|moss|seaweed|kelp|coral|mushroom_cluster|toadstool|fungi|flora|foliage|houseplant|monstera|ficus|pothos|terrarium|topiary|wreath|garland|poinsettia|stump|fallen_log|boulder|rock_cluster|ore_rock|crystal_node|geode)(?:_|$)|^plant_",
    re.I,
)
C12_RE = re.compile(
    r"(?:^|_)(?:c12|wall|door|doorway|doorframe|window|archway|portcullis|gatehouse|drawbridge|bridge|overpass|viaduct|stair|staircase|stairway|alley_stairs|escalator|elevator|foundation|floor_slab|roof|rooftop_shell|facade|shopfront|cornice|parapet|battlement|balcony|porch|veranda|awning|canopy_struct|column|pillar|pilaster|arch_entry|bleacher|grandstand|skatepark|halfpipe|quarterpipe|funbox|grind_rail|igloo|hotel_shell|guest_floor|tower_floor|skyscraper|cobblestone_road|road_tile|road_turn|road_straight|intersection|crosswalk|sidewalk|curb|highway_gantry|tollbooth|guardrail|jersey_barrier|barricade|fence|railing|balustrade|corrugated_shack|bunker_door|bulkhead|airlock_door|bus_shelter|lifeguard_tower|watchtower|urban_bollard)(?:_|$)|^frame_(?:single|double)_|^gas-canopy-roof$",
    re.I,
)

CAR_EXCLUDE_RE = re.compile(
    r"(?:bus_shelter|van_de_graaff|champagne|glass_coupe|cart_hotel|shopping_cart|bar_cart|tea_cart|serving_cart|utility_cart|library_cart|medical_cart|janitor_cart|hotdog_cart|food_cart|coffee_cart|luggage_cart|laundry_cart|golf_cart_bag)",
    re.I,
)
ARMORY_EXCLUDE_RE = re.compile(
    r"^(?:kit_knife|kitchen_knife|butter_knife|steak_knife|chef_knife|bread_knife|cheese_knife|cake_knife|palette_knife|putty_knife|craft_knife|xacto)|(?:glue_gun|heat_gun|caulk_gun|staple_gun|massage_gun|price_gun|barcode|water_gun_squirt|confetti_cannon|tshirt_cannon|foam_finger|rocket_popsicle|torpedo_level)",
    re.I,
)
FOLIAGE_EXCLUDE_RE = re.compile(
    r"(?:shoe_tree|coat_tree|cat_tree|hall_tree|mug_tree|jewelry_tree|skill_tree|family_tree|tree_topper|tree_skirt|tree_stand|flower_pot_bread|flour|bush_bearing|vinegar|vinyl|vintage|rose_gold|wine_rose|compass_rose|lily_pad_coaster|lotus_candle)",
    re.I,
)
C12_EXCLUDE_RE = re.compile(
    r"(?:wall_clock|wall_art|wall_mirror|wall_sconce|wall_shelf|wall_poster|wall_calendar|wall_phone|wall_outlet|wall_switch|wall_hook|wall_map|wall_plaque|window_fan|window_ac|window_squeegee|door_mat|door_stop|door_stopper|door_bell|door_knocker|roof_rack|stair_stepper|column_trophy|fence_foil)",
    re.I,
)


def classify_domain(asset_id: str, folder: str = "", category: str = "") -> str:
    aid = asset_id.lower()
    cat = (category or "").lower()
    fol = (folder or "").lower().replace("\\", "/")

    if fol == "out" or fol.startswith("delivery/"):
        if "marina" in fol or "dock" in aid or "boat" in aid or "buoy" in aid:
            return "boats_marina"
        return "c12_roads_bridges"

    if cat in ("marine_docks", "pirate_nautical"):
        return "boats_marina"
    if cat in ("sf_hangar",):
        return "planes_helis"
    if cat in (
        "c12_launchers",
        "scrap_weapons_turrets",
        "armor_weapon_racks",
        "rpg_helmets",
        "rpg_shields",
        "wizard_staves",
        "training_targets",
    ):
        return "launchers_armory_melee"
    if cat in (
        "auto_garage",
        "car_trinkets",
        "tld_engine",
        "vehicle",
        "vehicles",
        "gs_auto_shelf",
        "gs_forecourt",
        "mt_jumbo",
        "mt_rally",
    ):
        if BOAT_RE.search(aid):
            return "boats_marina"
        if PLANE_RE.search(aid):
            return "planes_helis"
        return "cars_garage"
    if cat in ("c12_forest", "flower_shop", "nature", "crystal_nodes"):
        return "foliage_trees"
    if (
        cat.startswith("c12_")
        or cat.startswith("rci_")
        or cat
        in (
            "roads",
            "house_openings",
            "rust_c12_skin",
            "vice_city_c12",
            "station_rooms",
            "station_structure",
            "station_doors",
            "dreamcast_tower",
            "residential_skins",
            "mt_track",
        )
    ):
        return "c12_roads_bridges"

    if aid.startswith("yacht_bollard") or BOAT_RE.search(aid):
        return "boats_marina"
    if PLANE_RE.search(aid):
        return "planes_helis"
    if (ARMORY_RE.search(aid) or aid.startswith("staff_of_")) and not ARMORY_EXCLUDE_RE.search(aid):
        return "launchers_armory_melee"
    if C12_RE.search(aid) and not C12_EXCLUDE_RE.search(aid):
        return "c12_roads_bridges"
    if CAR_RE.search(aid) and not CAR_EXCLUDE_RE.search(aid):
        return "cars_garage"
    if FOLIAGE_RE.search(aid) and not FOLIAGE_EXCLUDE_RE.search(aid):
        return "foliage_trees"

    if cat in ("cozy_garden", "blinds_and_plants", "garden"):
        if re.search(
            r"\b(tree|plant|flower|shrub|bush|fern|cactus|succulent|bonsai|planter|ivy|vine|herb)\b",
            aid,
            re.I,
        ) and not re.search(
            r"(blind|curtain|lantern|bench|gnome|hose|watering|trowel|shovel|wheelbarrow)",
            aid,
            re.I,
        ):
            return "foliage_trees"
    if cat == "robotics_drones" and re.search(r"(drone|quadcopter|uav|rotor|vtol|copter)", aid, re.I):
        return "planes_helis"

    return "junk_clutter"


def box_error(score_row: dict) -> float:
    for r in score_row.get("reasons") or []:
        if r.startswith("world sorted extents"):
            matches = re.findall(r"\[([^\]]+)\]", r)
            if len(matches) >= 2:
                got, want = (list(map(float, g.split(","))) for g in matches[:2])
                return max(abs(a - b) / max(b, 1.0) for a, b in zip(got, want))
    return 0.0


def inspect_glb(path: Path) -> dict:
    raw = path.read_bytes()
    size = len(raw)
    sha256 = hashlib.sha256(raw).hexdigest()
    if size < 20:
        return {"valid": False, "size": size, "sha256": sha256, "reason": "too_small_or_symlink_stub"}
    magic, version, _total_len, chunk0_len, chunk0_type = struct.unpack_from("<IIIII", raw, 0)
    if magic != 0x46546C67 or version != 2 or chunk0_type != 0x4E4F534A:
        return {"valid": False, "size": size, "sha256": sha256, "reason": "invalid_glb_header"}
    j = json.loads(raw[20 : 20 + chunk0_len].decode("utf-8"))

    ext_used = set(j.get("extensionsUsed") or [])
    root_exts = set((j.get("extensions") or {}).keys())
    nodes = j.get("nodes") or []
    node_exts = set()
    non_unit_scale = 0
    joints = 0
    colliders_implicit = 0
    colliders_convex = 0
    colliders_trimesh = 0

    for nd in nodes:
        sc = nd.get("scale")
        if sc and any(abs(float(x) - 1.0) > 1e-4 for x in sc):
            non_unit_scale += 1
        ne = nd.get("extensions") or {}
        node_exts.update(ne.keys())
        rb = ne.get("KHR_physics_rigid_bodies")
        if rb:
            if "joint" in rb:
                joints += 1
            if "collider" in rb:
                geom = rb["collider"].get("geometry") or {}
                if "shape" in geom:
                    colliders_implicit += 1
                elif geom.get("convexHull") is True:
                    colliders_convex += 1
                else:
                    colliders_trimesh += 1

    accessors = j.get("accessors") or []
    tris = 0
    for m in j.get("meshes") or []:
        for pr in m.get("primitives") or []:
            if pr.get("mode", 4) != 4:
                continue
            if "indices" in pr and pr["indices"] < len(accessors):
                tris += accessors[pr["indices"]].get("count", 0) // 3
            else:
                pos_idx = (pr.get("attributes") or {}).get("POSITION")
                if pos_idx is not None and pos_idx < len(accessors):
                    tris += accessors[pos_idx].get("count", 0) // 3

    all_exts = sorted(ext_used | root_exts | node_exts)
    return {
        "valid": True,
        "size": size,
        "sha256": sha256,
        "extensions": all_exts,
        "has_physics": "KHR_physics_rigid_bodies" in all_exts,
        "has_implicit_shapes": "KHR_implicit_shapes" in all_exts,
        "has_interactivity": "KHR_interactivity" in all_exts,
        "joints": joints,
        "colliders_implicit": colliders_implicit,
        "colliders_convex": colliders_convex,
        "colliders_trimesh": colliders_trimesh,
        "triangles": tris,
        "non_unit_scale": non_unit_scale,
    }


def load_metadata(src_root: Path) -> dict[str, str]:
    cat_by_id: dict[str, str] = {}
    wo_dir = src_root / "docs" / "metropolis-work-orders"
    jsonl_paths = sorted(wo_dir.glob("*.jsonl")) + [src_root / "sand3d" / "catalog" / "world_catalog_v1_b01.jsonl"]
    for p in jsonl_paths:
        if p.is_file():
            for line in p.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    r = json.loads(line)
                    aid = r.get("id")
                    if aid and aid not in cat_by_id:
                        cat_by_id[aid] = r.get("category") or r.get("family") or ""
    q_path = src_root / "sand3d" / "queue.json"
    if q_path.is_file():
        for r in json.loads(q_path.read_text(encoding="utf-8")):
            fam = r.get("family") or ""
            if r.get("id"):
                cat_by_id.setdefault(r["id"], fam)
            if r.get("out"):
                cat_by_id.setdefault(Path(r["out"]).stem, fam)
    return cat_by_id


def load_scores(jsonl_path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    if jsonl_path.is_file():
        for line in jsonl_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out[r["id"]] = r
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Read-only clean GLB vault consolidator for D:\\CubicWave.")
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--dst", type=Path, default=DEFAULT_DST)
    ap.add_argument("--min-v7-score", type=float, default=0.85)
    args = ap.parse_args()

    src_root: Path = args.src.resolve()
    dst_root: Path = args.dst.resolve()
    if dst_root == src_root or src_root in dst_root.parents:
        raise SystemExit("Refusing to write inside D:\\CubicWave (strict read-only source policy).")

    if dst_root.exists():
        shutil.rmtree(dst_root)

    subfolders = (
        "out_khr_kit",
        "delivery",
        "out_sand3d_modular",
        "out_sand3d_hf_props",
        "wishlist_v7_passed",
    )
    for sf in subfolders:
        (dst_root / sf).mkdir(parents=True, exist_ok=True)

    cat_by_id = load_metadata(src_root)
    seen_sha256: dict[str, str] = {}
    manifest_assets: list[dict] = []
    deduplicated_aliases: list[dict] = []
    excluded_summary = Counter()
    excluded_details: list[dict] = []

    def copy_and_record(
        src_path: Path,
        vault_folder: str,
        rel_target: str,
        extra: dict | None = None,
    ) -> bool:
        info = inspect_glb(src_path)
        src_rel = src_path.relative_to(src_root).as_posix()
        if not info["valid"]:
            excluded_summary[f"{vault_folder}:{info['reason']}"] += 1
            excluded_details.append({"source": src_rel, "reason": info["reason"]})
            return False
        if info["non_unit_scale"] > 0:
            excluded_summary[f"{vault_folder}:non_unit_node_scale"] += 1
            excluded_details.append({"source": src_rel, "reason": "non_unit_node_scale_raw_bpy_export"})
            return False
        sha = info["sha256"]
        if sha in seen_sha256:
            excluded_summary[f"{vault_folder}:sha256_duplicate"] += 1
            deduplicated_aliases.append(
                {
                    "duplicate_source": src_rel,
                    "canonical_vault_path": seen_sha256[sha],
                    "sha256": sha,
                    "bytes": info["size"],
                }
            )
            return False

        dst_rel = f"{vault_folder}/{rel_target}"
        dst_path = dst_root / vault_folder / rel_target
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dst_path)
        seen_sha256[sha] = dst_rel

        stem = src_path.stem
        src_dir = src_path.parent.relative_to(src_root).as_posix()
        cat = cat_by_id.get(stem, "")
        domain = classify_domain(stem, src_dir, cat)

        rec = {
            "id": stem,
            "vault_folder": vault_folder,
            "vault_path": dst_rel,
            "source_path": src_rel,
            "domain": domain,
            "category": cat,
            "bytes": info["size"],
            "sha256": sha,
            "triangles": info["triangles"],
            "extensions": info["extensions"],
            "has_physics": info["has_physics"],
            "has_implicit_shapes": info["has_implicit_shapes"],
            "has_interactivity": info["has_interactivity"],
            "joints": info["joints"],
            "colliders_implicit": info["colliders_implicit"],
            "colliders_convex": info["colliders_convex"],
            "colliders_trimesh": info["colliders_trimesh"],
        }
        if extra:
            rec.update(extra)
        manifest_assets.append(rec)
        return True

    # 1. out/ -> out_khr_kit/
    for p in sorted((src_root / "out").glob("*.glb")):
        copy_and_record(p, "out_khr_kit", p.name)

    # 2. out_sand3d/*.glb -> out_sand3d_modular/ (before delivery/ so canonical module owns shared SHA-256)
    for p in sorted((src_root / "out_sand3d").rglob("*.glb")):
        copy_and_record(p, "out_sand3d_modular", p.name)

    # 3. delivery/**/*.glb -> delivery/<subpath> (deduplicates 122 byte-identical copies of out_sand3d_modular)
    for p in sorted((src_root / "delivery").rglob("*.glb")):
        rel_in_delivery = p.relative_to(src_root / "delivery").as_posix()
        copy_and_record(p, "delivery", rel_in_delivery)

    # 4. out_sand3d_hf/*.glb -> out_sand3d_hf_props/
    for p in sorted((src_root / "out_sand3d_hf").glob("*.glb")):
        copy_and_record(p, "out_sand3d_hf_props", p.name)

    # 5. renders/wishlist_retry/glb + renders/wishlist_run/glb -> wishlist_v7_passed/
    # Strictly require new >= 0.85 (zero-Z-fight & single connected BVHTree island) and prefer wishlist_retry!
    run_scores = load_scores(src_root / "renders" / "wishlist_run" / "rescore" / "fixed_scores.jsonl")
    retry_scores = load_scores(src_root / "renders" / "wishlist_retry" / "rescore" / "fixed_scores.jsonl")

    retry_glbs = {p.stem: p for p in sorted((src_root / "renders" / "wishlist_retry" / "glb").glob("*.glb"))}
    run_glbs = {p.stem: p for p in sorted((src_root / "renders" / "wishlist_run" / "glb").glob("*.glb"))}

    chosen_wishlist: dict[str, tuple[Path, str, dict]] = {}
    for stem, p in retry_glbs.items():
        sc = retry_scores.get(stem)
        if sc and sc["new"] >= args.min_v7_score and not any("zfight" in r for r in (sc.get("reasons") or [])):
            chosen_wishlist[stem] = (p, "wishlist_retry", sc)
        else:
            excluded_summary["wishlist_retry:below_v7_threshold"] += 1

    for stem, p in run_glbs.items():
        if stem in chosen_wishlist:
            excluded_summary["wishlist_run:superseded_by_wishlist_retry"] += 1
            continue
        sc = run_scores.get(stem)
        if sc and sc["new"] >= args.min_v7_score and not any("zfight" in r for r in (sc.get("reasons") or [])):
            chosen_wishlist[stem] = (p, "wishlist_run", sc)
        else:
            excluded_summary["wishlist_run:failed_strict_v7_zfight_or_connectivity"] += 1

    for stem in sorted(chosen_wishlist):
        p, origin_run, sc = chosen_wishlist[stem]
        reasons = sc.get("reasons") or []
        copy_and_record(
            p,
            "wishlist_v7_passed",
            p.name,
            extra={
                "wishlist_origin": origin_run,
                "v7_score": sc["new"],
                "v7_reasons": reasons,
                "v7_strict_zero_reasons": len(reasons) == 0,
                "v7_box_error_le_5pct": box_error(sc) <= 0.05,
            },
        )

    # Compute summary aggregates
    by_folder = Counter(a["vault_folder"] for a in manifest_assets)
    bytes_by_folder = Counter()
    for a in manifest_assets:
        bytes_by_folder[a["vault_folder"]] += a["bytes"]

    by_domain = Counter(a["domain"] for a in manifest_assets)
    total_bytes = sum(a["bytes"] for a in manifest_assets)

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_root": src_root.as_posix(),
        "vault_root": dst_root.as_posix(),
        "min_v7_score": args.min_v7_score,
        "total_clean_glbs": len(manifest_assets),
        "unique_sha256_count": len(seen_sha256),
        "total_bytes": total_bytes,
        "total_mib": round(total_bytes / (1024 * 1024), 2),
        "total_mb_decimal": round(total_bytes / 1_000_000, 2),
        "counts_by_vault_folder": {
            sf: {
                "count": by_folder[sf],
                "bytes": bytes_by_folder[sf],
                "mib": round(bytes_by_folder[sf] / (1024 * 1024), 2),
                "mb_decimal": round(bytes_by_folder[sf] / 1_000_000, 2),
            }
            for sf in subfolders
        },
        "counts_by_domain": {d: by_domain[d] for d in DOMAINS},
        "khr_extension_counts": {
            "KHR_physics_rigid_bodies": sum(1 for a in manifest_assets if a["has_physics"]),
            "KHR_implicit_shapes": sum(1 for a in manifest_assets if a["has_implicit_shapes"]),
            "KHR_interactivity": sum(1 for a in manifest_assets if a["has_interactivity"]),
            "plain_static_pbr": sum(
                1
                for a in manifest_assets
                if not (a["has_physics"] or a["has_implicit_shapes"] or a["has_interactivity"])
            ),
            "articulated_assets_with_joints": sum(1 for a in manifest_assets if a["joints"] > 0),
            "total_joints": sum(a["joints"] for a in manifest_assets),
        },
        "wishlist_v7_breakdown": {
            "total_passed_ge_085": by_folder["wishlist_v7_passed"],
            "from_wishlist_run": sum(
                1 for a in manifest_assets if a.get("wishlist_origin") == "wishlist_run"
            ),
            "from_wishlist_retry": sum(
                1 for a in manifest_assets if a.get("wishlist_origin") == "wishlist_retry"
            ),
            "strict_zero_reasons": sum(
                1 for a in manifest_assets if a.get("v7_strict_zero_reasons") is True
            ),
            "strict_box_error_le_5pct": sum(
                1 for a in manifest_assets if a.get("v7_box_error_le_5pct") is True
            ),
        },
        "deduplicated_sha256_alias_count": len(deduplicated_aliases),
        "excluded_counts": dict(excluded_summary),
    }

    manifest_path = dst_root / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "summary": summary,
                "excluded_non_wishlist_details": excluded_details,
                "deduplicated_sha256_aliases": deduplicated_aliases,
                "assets": manifest_assets,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
