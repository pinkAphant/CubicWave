"""prop_dresser: 1100 x 500 x 950 dresser, 38 kg, two prismatic drawers.

Carcass: outer box minus two drawer cavities (x -525..525, y 0..460,
z 60..300 and z 310..550) and a toe kick (y 0..30, z 0..40); two recessed
panels cut into the upper front (z 590..870). Each drawer: front panel + bin
(bottom, sides, back), 15 mm shadow reveal, finger-pull slot. Joints
drawer_bottom / drawer_top: prismatic, axis -Y (gl +Z front), 0..350 mm.
ONE static `body` + two moving drawer solids.
"""
import sand3d as s3d

W, D, H = 1100, 500, 950

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 38.0, "drawer_bottom": 9.0, "drawer_top": 9.0},
    "root_extras": {
        "propRole": "dresser",
        "socketType": "floor",
        "contactDots": [],
    },
}


def drawer(name, z0):
    """Front + bin for one drawer; z0 = the front panel's base."""
    front = s3d.chamfer(s3d.at(s3d.box(f"{name}_front", 1040, 16, 236), y=23, z=z0),
                        2, "side")
    leaf = s3d.join(front, s3d.at(s3d.box(f"{name}_bin_bottom", 1032, 400, 14),
                                  y=231, z=z0 + 2))
    for sx in (-1, 1):
        leaf = s3d.join(leaf, s3d.at(s3d.box(f"{name}_bin_side", 14, 400, 214),
                                     x=512 * sx, y=231, z=z0 + 2))
    leaf = s3d.join(leaf, s3d.at(s3d.box(f"{name}_bin_back", 1032, 14, 214),
                                 y=424, z=z0 + 2))
    pull = s3d.at(s3d.box(f"{name}_finger_pull", 160, 24, 36), y=20, z=z0 + 200)
    leaf = s3d.cut(leaf, pull)
    return leaf


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1100, 500, 950), y=250, z=0),
                       5, ["top", "side"])          # y 0..500
    cav_b = s3d.at(s3d.box("cav_drawer_bottom", 1050, 480, 240), y=220, z=60)  # y -20..460
    cav_t = s3d.at(s3d.box("cav_drawer_top", 1050, 480, 240), y=220, z=310)
    toe = s3d.at(s3d.box("toe_kick", 1020, 30, 40), y=15, z=0)
    body = s3d.cut(body, cav_b, cav_t, toe)
    for x0, tag in ((-265, "l"), (265, "r")):
        panel = s3d.at(s3d.box(f"recess_panel_{tag}", 420, 8, 280), x=x0, y=4, z=590)
        body = s3d.cut(body, panel)
    bottom = drawer("drawer_bottom", 62)
    top = drawer("drawer_top", 312)
    s3d.joint("drawer_bottom", bottom, on=s3d.bbox(body, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 350))
    s3d.joint("drawer_top", top, on=s3d.bbox(body, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 350))
    return s3d.assembly("prop_dresser", body, bottom, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_dresser.glb")
