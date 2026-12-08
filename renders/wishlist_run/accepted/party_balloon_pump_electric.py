"""Dual-nozzle pink electric party balloon inflator seated at z=0."""
import sand3d as s3d

PINK = ("plastic", "#ec4899")
BLUE = ("plastic", "#38bdf8")
DARK = ("rubber", "#22252a")


def build():
    parts = []
    # Main blower housing (140 x 110 x 110 at z=0)
    housing = s3d.at(s3d.material(s3d.box("blower_housing", 140, 110, 110), *PINK), x=-35, z=0)
    parts.append(housing)

    # Top handle bar (z=110..165)
    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.box("blower_handle", 110, 24, 16), *PINK), x=-35, z=149)
        parts.append(handle)
        for hx in (-82, 12):
            parts.append(s3d.at(s3d.material(s3d.box(f"handle_post_{hx}", 16, 24, 30), *PINK), x=hx, z=110))

    # Twin blue push-down inflation nozzles on top
    with s3d.facets(8):
        for i, nx in enumerate((-75, 5)):
            nozzle = s3d.at(s3d.material(s3d.cylinder(f"inflation_nozzle_{i}", 28, 40), *BLUE), x=nx, y=0, z=110)
            parts.append(nozzle)

    # Coiled cord on side (reaches x=+105 -> total X = 210 mm)
    with s3d.facets(6):
        cord = s3d.at(s3d.material(s3d.cylinder("coiled_cord", 16, 70), *DARK), x=70, y=0, z=20, ry=90)
        parts.append(cord)

    return s3d.assembly("party_balloon_pump_electric", *parts)
