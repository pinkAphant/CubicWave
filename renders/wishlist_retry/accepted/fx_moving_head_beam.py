"""Club painted_metal moving-head beam fixture with dual-arm yoke and cyan front lens."""
import sand3d as s3d

DARK = ("painted_metal", "#22252A")
CYAN = ("light", "#48E8FF")


def build():
    parts = []
    # Weighted floor base seated at z=0
    base = s3d.at(s3d.material(s3d.box("fixture_base", 280, 240, 40), *DARK), z=0)
    parts.append(base)

    # Dual-arm yoke uprights + crossbar
    for side, sx in [("left", -120), ("right", 120)]:
        arm = s3d.at(s3d.material(s3d.box(f"yoke_arm_{side}", 28, 28, 220), *DARK), x=sx, z=40)
        parts.append(arm)
    crossbar = s3d.at(s3d.material(s3d.box("yoke_crossbar", 268, 32, 32), *DARK), z=260)
    parts.append(crossbar)

    # Motorized drum head + front lens
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("moving_head_drum", 200, 180), *DARK), y=90, z=220, rx=90)
        lens = s3d.at(s3d.material(s3d.cylinder("front_lens", 150, 24), *CYAN), y=-90, z=220, rx=90)
        parts.extend([drum, lens])

    return s3d.assembly("fx_moving_head_beam", *parts)
