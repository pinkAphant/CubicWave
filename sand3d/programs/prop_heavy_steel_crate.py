"""prop_heavy_steel_crate: 1000 x 1000 x 1000 ribbed shipping cube, 85 kg.

Box chamfered 12 mm on every edge; four vertical rib channels cut into each of
the four side faces (50 wide, 25 deep, z 40..960) and four channels across the
top; two 320 x 1000 x 80 forklift pockets tunnel through at z 30..110.
ONE static `body`.
"""
import sand3d as s3d

W, D, H = 1000, 1000, 1000
PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 85.0},
    "root_extras": {
        "propRole": "heavy_steel_crate",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.box("body", 1000, 1000, 1000)
    body = s3d.chamfer(body, 12, ["top", "bottom", "side"])
    tools = []
    for k, c in enumerate((-360, -120, 120, 360)):
        for s in (+1, -1):
            tools.append(s3d.at(s3d.box(f"rib_x_{k}_{s}", 60, 50, 920),
                                x=490 * s, y=c, z=500))
            tools.append(s3d.at(s3d.box(f"rib_y_{k}_{s}", 50, 60, 920),
                                x=c, y=490 * s, z=500))
        tools.append(s3d.at(s3d.box(f"rib_top_{k}", 50, 1040, 60),
                            x=c, y=0, z=990))
    body = s3d.cut(body, *tools)
    pockets = [s3d.at(s3d.box(f"fork_pocket_{s}", 320, 1000, 80),
                      x=250 * s, y=0, z=70) for s in (+1, -1)]
    body = s3d.cut(body, *pockets)
    return s3d.assembly("prop_heavy_steel_crate", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_heavy_steel_crate.glb")
