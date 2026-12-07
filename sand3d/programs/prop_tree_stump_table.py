"""prop_tree_stump_table — Whimsical North Woods Carved Tree-Stump Clubhouse Table (1100 x 1100 x 750 mm, 65 kg).

Flared root base (1100 x 1100 mm), bark trunk waist (#5c4028), planed smooth
12-gon heartwood tabletop at z = 750 mm (#d4a373) with inlaid compass star / ring
detail and a small bracket mushroom (#d85a2a) growing on the side.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 1100, 1100, 750
BARK = ("pine", "#5c4028")
HEARTWOOD = ("pine", "#d4a373")
INLAY = ("walnut", "#3b2314")
MUSHROOM = ("plastic", "#d85a2a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 65.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "stump_table",
        "socketType": "floor",
    },
}


def build():
    # Bark trunk waist with flared base and tabletop rim (z = 0..730)
    body = s3d.loft(
        "body",
        s3d.at(s3d.polygon(12, 860), z=0),
        s3d.at(s3d.polygon(12, 620), z=340),
    )
    upper_trunk = s3d.loft(
        "upper_trunk",
        s3d.at(s3d.polygon(12, 620), z=340),
        s3d.at(s3d.polygon(12, 920), z=730),
    )
    body = s3d.join(body, upper_trunk)

    # Flared root toes reaching exact 1100 x 1100 mm footprint at z = 0
    for angle in (0, 90):
        root_cross = s3d.loft(
            "root_flare",
            s3d.at(s3d.rect(1100, 240), z=0),
            s3d.at(s3d.rect(640, 150), z=320),
        )
        body = s3d.join(body, s3d.at(root_cross, rz=angle))
    for angle in (45, 135):
        diag_root = s3d.loft(
            "diag_root",
            s3d.at(s3d.rect(980, 180), z=0),
            s3d.at(s3d.rect(600, 120), z=240),
        )
        body = s3d.join(body, s3d.at(diag_root, rz=angle))
    s3d.material(body, *BARK)

    # Planed smooth 12-gon heartwood tabletop (z = 720..746)
    tabletop = s3d.material(
        s3d.at(s3d.extrude("heartwood_top", s3d.polygon(12, 860), 26), z=720),
        *HEARTWOOD,
    )

    # Inlaid compass star & ring detail closing exact z = 750 mm
    ring = s3d.at(s3d.tube("compass_inlay", 560, 500, 10), z=740)
    star_ns = s3d.at(s3d.box("star_ns", 640, 44, 10), z=740)
    star_ew = s3d.at(s3d.box("star_ew", 44, 640, 10), z=740)
    inlay = s3d.material(s3d.join(ring, star_ns, star_ew), *INLAY)

    # Small bracket mushroom growing on the trunk side
    mush_lower = s3d.loft(
        "bracket_mushroom",
        s3d.at(s3d.polygon(8, 120), x=330, y=140, z=360),
        s3d.at(s3d.polygon(8, 220), x=370, y=160, z=400),
    )
    mush_cap = s3d.loft(
        "mush_cap",
        s3d.at(s3d.polygon(8, 220), x=370, y=160, z=400),
        s3d.at(s3d.polygon(8, 80), x=360, y=155, z=435),
    )
    mushroom = s3d.material(s3d.join(mush_lower, mush_cap), *MUSHROOM)

    return s3d.assembly("prop_tree_stump_table", body, tabletop, inlay, mushroom)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_tree_stump_table.glb")
