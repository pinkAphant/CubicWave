"""20-ton H-frame hydraulic shop press with pinned arbor bed and bottle jack."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
STEEL = ("steel", "#383C42")
CHROME = ("chrome", "#D4DAE0")


def build():
    parts = []
    # Base C-channel bed (780 x 640 x 120 mm at z=0)
    base = s3d.at(s3d.material(s3d.box("press_base_bed", 780, 640, 120), *BLUE), z=0)
    parts.append(base)

    # Two C-channel uprights (z=120..1560)
    for side, sx in [("left", -330), ("right", 330)]:
        upright = s3d.at(s3d.material(s3d.box(f"upright_{side}", 120, 140, 1440), *BLUE), x=sx, z=120)
        parts.append(upright)

    # Overhead top beam (z=1560..1680)
    top_beam = s3d.at(s3d.material(s3d.box("press_top_beam", 780, 160, 120), *BLUE), z=1560)
    parts.append(top_beam)

    # Lower press plate + upper moving ram plate + chrome piston
    lower_plate = s3d.at(s3d.material(s3d.box("lower_press_plate", 420, 260, 40), *STEEL), z=120)
    ram_plate = s3d.at(s3d.material(s3d.box("ram_press_plate", 420, 260, 40), *STEEL), z=620)
    ram_piston = s3d.at(s3d.material(s3d.box("ram_piston", 110, 110, 920), *CHROME), z=660)
    ram_group = s3d.group("ram_press_group", ram_plate, ram_piston)
    parts.append(lower_plate)
    parts.append(s3d.joint("ram_press", ram_group, on=s3d.bbox(top_beam, "-Z"), kind="prismatic", axis="-Z", range=(0, 240)))

    # Overhead hydraulic bottle jack (cyl d=140, h=220)
    with s3d.facets(10):
        jack = s3d.at(s3d.material(s3d.cylinder("bottle_jack", 140, 220), *STEEL), z=1340)
        parts.append(jack)

    return s3d.assembly("shop_20ton_hydraulic_press", *parts)
