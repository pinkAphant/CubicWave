"""smash_crate_milk_plastic — 340x340x290 mm molded red plastic open-top milk crate.

Rigid lattice bin: solid floor (z=0..20), four recessed corner posts, reinforced top rim with
cut hand-grip slots, and side walls of horizontal bands plus vertical bars forming clean 3x2
grid-window openings on every face. Dynamic physics prop (2 kg).
"""
import sand3d as s3d

W, H = 340, 290
RED = ("plastic", "#c1272d")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "crate_floor",
    "mass_kg": {"crate_floor": 2.0},
    "root_extras": {"propRole": "smash_crate_milk", "socketType": "prop", "contactDots": []},
}


def build():
    parts = [s3d.material(s3d.at(s3d.box("crate_floor", 288, 288, 20), z=0), *RED)]

    # recessed corner posts
    for i, (xc, yc) in enumerate(((-155, -155), (155, -155), (-155, 155), (155, 155))):
        parts.append(s3d.material(s3d.at(s3d.box(f"corner_post_{i}", 30, 30, 250), x=xc, y=yc, z=0), *RED))

    # reinforced top rim (long rails carry hand-grip slots)
    for i, yc in enumerate((-158, 158)):
        rail = s3d.box(f"rim_long_{i}", W, 16, 40)
        rail = s3d.cut(rail, s3d.at(s3d.box(f"rim_grip_tool_{i}", 120, 40, 20), z=15))
        parts.append(s3d.material(s3d.at(rail, y=yc, z=250), *RED))
    for i, xc in enumerate((-158, 158)):
        parts.append(s3d.material(s3d.at(s3d.box(f"rim_short_{i}", 16, 300, 40), x=xc, z=250), *RED))

    # lattice side walls: bottom band, mid bar, two vertical bars per face -> 3x2 windows
    for i, yc in enumerate((-162, 162)):
        parts.append(s3d.material(s3d.at(s3d.box(f"band_long_{i}", 280, 16, 50), y=yc, z=20), *RED))
        parts.append(s3d.material(s3d.at(s3d.box(f"mid_long_{i}", 280, 16, 20), y=yc, z=145), *RED))
        for j, xc in enumerate((-47, 47)):
            parts.append(s3d.material(s3d.at(s3d.box(f"vbar_long_{i}_{j}", 16, 16, 180), x=xc, y=yc - 4 if yc > 0 else yc + 4, z=70), *RED))
    for i, xc in enumerate((-162, 162)):
        parts.append(s3d.material(s3d.at(s3d.box(f"band_short_{i}", 16, 280, 50), x=xc, z=20), *RED))
        parts.append(s3d.material(s3d.at(s3d.box(f"mid_short_{i}", 16, 280, 20), x=xc, z=145), *RED))
        for j, yc in enumerate((-47, 47)):
            parts.append(s3d.material(s3d.at(s3d.box(f"vbar_short_{i}_{j}", 16, 16, 180), x=xc - 4 if xc > 0 else xc + 4, y=yc, z=70), *RED))

    return s3d.assembly("smash_crate_milk_plastic", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_crate_milk_plastic.glb")
