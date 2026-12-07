"""Search and compile 3D objects from Sandflow's Hugging Face `sand3d` 106k dataset suite.

Datasets (Apache-2.0 / CC BY 4.0):
  cad        Sandflow/sand3d-cad        (24,495 CAD parts/assemblies)
  objaverse  Sandflow/sand3d-objaverse  (66,887 Objaverse meshes -> sand3d programs)
  articraft  Sandflow/sand3d-articraft  ( 9,209 articulated objects with joints)
  simready   Sandflow/sand3d-simready   ( 2,334 NVIDIA SimReady props)
  automate   Sandflow/sand3d-automate   ( 3,169 AutoMate assemblies)

Examples:
  .venv-sand3d/bin/python sand3d/hf_fetch.py search chair --dataset simready --limit 5
  .venv-sand3d/bin/python sand3d/hf_fetch.py compile simready <id> --out out_sand3d_hf/chair.glb
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "tools"))

DATASETS = {
    "cad": "hf://datasets/Sandflow/sand3d-cad/data/**/*.parquet",
    "objaverse": "hf://datasets/Sandflow/sand3d-objaverse/data/**/*.parquet",
    "articraft": "hf://datasets/Sandflow/sand3d-articraft/data/**/*.parquet",
    "simready": "hf://datasets/Sandflow/sand3d-simready/data/**/*.parquet",
    "automate": "hf://datasets/Sandflow/sand3d-automate/data/**/*.parquet",
}


def _slug(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]+", "_", s).strip("_").lower() or "hf_piece"


def _connect():
    import duckdb
    return duckdb.connect()


def cmd_search(args: argparse.Namespace) -> int:
    if args.dataset not in DATASETS:
        print(f"unknown dataset {args.dataset!r}; choose from {sorted(DATASETS)}", file=sys.stderr)
        return 2
    pat = DATASETS[args.dataset]
    q = f"%{args.query.lower()}%"
    con = _connect()
    sql = """
        SELECT id, family, entry, n_joints, round(f_score, 3) AS f_score, license
        FROM read_parquet(?)
        WHERE (lower(id) LIKE ? OR lower(family) LIKE ? OR lower(entry) LIKE ?)
          AND f_score >= ?
        ORDER BY f_score DESC, length(program) ASC
        LIMIT ?
    """
    rows = con.execute(sql, [pat, q, q, q, args.min_score, args.limit]).fetchall()
    if not rows:
        print(f"no matches for {args.query!r} in {args.dataset}")
        return 1
    print(f"{'id':<48} {'family':<24} {'entry':<22} {'joints':>6} {'f_score':>7}  license")
    for rid, fam, entry, nj, fs, lic in rows:
        print(f"{str(rid):<48} {str(fam):<24} {str(entry):<22} {int(nj):>6} {float(fs):>7.3f}  {lic}")
    return 0


def cmd_compile(args: argparse.Namespace) -> int:
    if args.dataset not in DATASETS:
        print(f"unknown dataset {args.dataset!r}; choose from {sorted(DATASETS)}", file=sys.stderr)
        return 2
    pat = DATASETS[args.dataset]
    con = _connect()
    row = con.execute(
        "SELECT id, family, entry, n_joints, f_score, program FROM read_parquet(?) WHERE id = ? LIMIT 1",
        [pat, args.id],
    ).fetchone()
    if not row:
        print(f"id {args.id!r} not found in {args.dataset}", file=sys.stderr)
        return 1
    rid, fam, entry, nj, fscore, program = row
    slug = _slug(args.name or entry or rid)
    prog_path = Path(args.save_program) if args.save_program else ROOT / "sand3d" / "programs" / f"hf_{slug}.py"
    out_glb = Path(args.out) if args.out else ROOT / "out_sand3d_hf" / f"hf_{slug}.glb"
    if not out_glb.is_absolute():
        out_glb = ROOT / out_glb
    if not prog_path.is_absolute():
        prog_path = ROOT / prog_path

    prog_path.parent.mkdir(parents=True, exist_ok=True)
    out_glb.parent.mkdir(parents=True, exist_ok=True)

    import sand3d as s3d
    from sand3d import _core
    from sand3d.urdf import Mechanism
    from export_khr import export_piece

    s3d.empty_scene()
    ns: dict = {}
    exec(compile(program, str(prog_path), "exec"), ns)
    if entry not in ns:
        print(f"entry function {entry!r} not defined in program for {rid}", file=sys.stderr)
        return 1
    built = ns[entry]()
    s3d.at(built, z=0)
    root = getattr(built, "root", built)
    mech = Mechanism(root)
    statics = [ob for ob in mech.members if ob.type == "MESH" and mech.body(ob) is None]
    first_static = min((_core.given_name(ob) for ob in statics), default=_core.given_name(root))

    meta: dict = {
        "colliderMode": args.collider_mode,
        "root_extras": {"propRole": slug, "socketType": "floor", "contactDots": []},
    }
    if not args.static:
        meta["dynamic_root"] = True
        meta["root_node"] = first_static
        if args.mass is not None:
            meta["mass_kg"] = {first_static: args.mass}

    wrapped = (
        program.rstrip()
        + "\n\n\nPIECE_META = "
        + repr(meta)
        + f"\n\n\ndef build():\n    return {entry}()\n"
    )
    prog_path.write_text(wrapped)
    summary = export_piece(built, out_glb, meta=meta)
    print(f"compiled {rid} ({fam}, entry={entry}, f={fscore:.3f}, joints={nj}) -> {out_glb}")
    print(f"  saved program: {prog_path}")
    print(f"  khr summary:   {summary}")

    if not args.no_validate:
        env = {**os.environ, "GLTF_DIR": str(out_glb.parent), "REPORT_OUT": ""}
        r = subprocess.run(["bash", "tools/validate_external.sh"], cwd=ROOT, env=env, capture_output=True, text=True)
        verdict = re.search(rf"FILE: .*{re.escape(out_glb.name)}\n=+\nVerdict: ([^\n]+)", r.stdout)
        print(f"  validator:     {verdict.group(1) if verdict else f'rc={r.returncode}'}")
        if r.returncode != 0 or not verdict or not verdict.group(1).startswith("VALID"):
            print(r.stdout)
            print(r.stderr)
            return 1
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("search", help="Search Sandflow HF sand3d Parquet datasets")
    sp.add_argument("query", help="Case-insensitive substring matched against id, family, entry")
    sp.add_argument("--dataset", default="simready", choices=sorted(DATASETS))
    sp.add_argument("--min-score", type=float, default=0.7)
    sp.add_argument("--limit", type=int, default=10)

    cp = sub.add_parser("compile", help="Fetch one HF sand3d program and compile to KHR .glb")
    cp.add_argument("dataset", choices=sorted(DATASETS))
    cp.add_argument("id", help="Exact dataset id column value")
    cp.add_argument("--out", default="", help="Output .glb path (default out_sand3d_hf/hf_<slug>.glb)")
    cp.add_argument("--save-program", default="", help="Where to save wrapped .py (default sand3d/programs/hf_<slug>.py)")
    cp.add_argument("--name", default="", help="Override slug name")
    cp.add_argument("--mass", type=float, default=None, help="Explicit root mass_kg override")
    cp.add_argument("--collider-mode", default="convexHull", choices=["box", "convexHull", "trimesh", "none"])
    cp.add_argument("--static", action="store_true", help="Export static kinematic body instead of dynamic prop")
    cp.add_argument("--no-validate", action="store_true", help="Skip Khronos glTF-Validator check")

    args = ap.parse_args()
    return cmd_search(args) if args.cmd == "search" else cmd_compile(args)


if __name__ == "__main__":
    sys.exit(main())
