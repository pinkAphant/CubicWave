"""prop_wooden_loot_crate: 800 x 800 x 800 pine loot chest, 22 kg, hinged lid.

Chest: 800 x 800 x 760 (y 0..800) with an open-top interior cavity cut
(x -370..370, y 30..770, z 60..770 — 30 walls, 60 floor), chamfered 8 all
round. Lid leaf: 800 x 800 x 40 slab (z 760..800) with a 12 deep recessed top
panel. Joint lid_hinge: revolute, axis -X, 0..105 deg, pinned on the body's
back-top edge (+Y+Z) — the front edge swings up and over like a chest lid.
ONE static `body` + one lid leaf.
"""
import sand3d as s3d

W, D, H = 800, 800, 800

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 22.0, "lid_hinge": 13.0},
    "root_extras": {
        "propRole": "wooden_loot_crate",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 800, 800, 760), y=400, z=0),
                       8, ["top", "bottom", "side"])   # y 0..800
    cav = s3d.at(s3d.box("cav_interior", 740, 740, 710), y=400, z=60)
    body = s3d.cut(body, cav)
    lid = s3d.chamfer(s3d.at(s3d.box("lid", 800, 800, 40), y=400, z=760),
                      10, "top")
    lid = s3d.chamfer(lid, 4, "side")
    panel = s3d.at(s3d.box("lid_panel_recess", 680, 680, 14), y=400, z=788)
    lid = s3d.cut(lid, panel)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"),
              axis="-X", range=(0, 105))
    return s3d.assembly("prop_wooden_loot_crate", body, lid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_wooden_loot_crate.glb")
