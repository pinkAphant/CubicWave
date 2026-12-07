"""C12 3000x3000x3000 mm basement structural cross-girder bay seated at z=0."""
import sand3d as s3d
from c12_rambler_common import box

STEEL = ("steel", "#7e848a")
PAINTED_METAL = ("painted_metal", "#384858")


def cyl(name, d, h, material, x=0, y=0, z=0, facets=12):
    with s3d.facets(facets):
        ob = s3d.at(s3d.cylinder(name, d, h), x=x, y=y, z=z)
    return s3d.material(ob, *material)


def build():
    parts = [
        box("footing_baseplate", 320, 320, 24, STEEL),
        cyl("lally_column", 114, 2716, PAINTED_METAL, z=24, facets=12),
        box("cap_bearing_plate", 280, 280, 20, STEEL, z=2740),
        # Primary X-axis wide-flange steel girder (z = 2760..3000, span X = 3000)
        box("main_bottom_flange", 3000, 220, 20, STEEL, z=2760),
        box("main_web", 3000, 16, 200, STEEL, z=2780),
        box("main_top_flange", 3000, 220, 20, STEEL, z=2980),
    ]
    # Orthogonal Y-axis cross-girders framed flush into main girder (+/-Y wings, span Y = 3000)
    wing_len = (3000 - 220) // 2  # 1390 mm each side of main flange
    for sy, tag in ((-1, "south"), (1, "north")):
        yc = sy * (110 + wing_len // 2)
        parts.append(box(f"cross_bottom_flange_{tag}", 180, wing_len, 18, STEEL, y=yc, z=2780))
        parts.append(box(f"cross_web_{tag}", 14, wing_len, 164, STEEL, y=yc, z=2798))
        parts.append(box(f"cross_top_flange_{tag}", 180, wing_len, 18, STEEL, y=yc, z=2962))
        parts.append(box(f"web_stiffener_{tag}", 96, 14, 200, PAINTED_METAL, x=0, y=sy * 62, z=2780))
    return s3d.assembly("c12_rambler_bsmt_lally_beam_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_bsmt_lally_beam_3x3.glb")
