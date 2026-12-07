"""Vintage 1970s woodgrain-panel 23-channel trucker CB radio in U-shaped dash bracket (225x210x105 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#6E462A")
CHROME = ("chrome", "#C6CDD4")
BRACKET = ("steel", "#34383C")


def build():
    parts = []
    # U-shaped dash mounting bracket seated on bottom
    parts.append(s3d.material(s3d.box("u_bottom", 225, 48, 12), *BRACKET))
    for sx in (-108, 108):
        parts.append(s3d.at(s3d.material(s3d.box(f"u_arm_{sx}", 10, 48, 78), *BRACKET), x=sx, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("radio_box", 198, 205, 66), *WALNUT), z=26))
    parts.append(s3d.at(s3d.material(s3d.box("trim", 198, 12, 66), *CHROME), y=-104, z=26))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ch_knob", 34, 20), *CHROME), x=56, y=-112, z=58, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vol_knob", 22, 18), *CHROME), x=-58, y=-112, z=58, rx=90))
    asm = s3d.assembly("cb_radio_woodgrain_bracket", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
