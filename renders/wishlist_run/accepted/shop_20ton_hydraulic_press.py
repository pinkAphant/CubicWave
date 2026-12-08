"""20-ton H-frame hydraulic shop press with pinned arbor bed and ram_press."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
STEEL = ("steel", "#383C42")
CHROME = ("chrome", "#C4CCD2")
RED = ("painted_metal", "#B83228")


def build():
    parts = []
    # Base plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("press_base_plate", 780, 640, 48), *BLUE), z=0)
    parts.append(base_plate)

    # Twin C-channel uprights (780 mm wide)
    for side, sx in [("left", -350), ("right", 350)]:
        upright = s3d.at(s3d.material(s3d.box(f"upright_{side}", 80, 120, 1632), *BLUE), x=sx, z=48)
        parts.append(upright)

    # Overhead crossbeam
    crossbeam = s3d.at(s3d.material(s3d.box("press_crossbeam", 780, 120, 100), *BLUE), z=1580)
    parts.append(crossbeam)

    # Pinned steel arbor bed + lower press plate
    bed = s3d.at(s3d.material(s3d.box("arbor_bed", 620, 220, 48), *STEEL), z=48)
    lower_plate = s3d.at(s3d.material(s3d.box("lower_press_plate", 260, 200, 36), *STEEL), z=96)
    parts.extend([bed, lower_plate])

    # Moving ram plate + chrome ram rod + bottle jack on crossbeam
    ram_plate = s3d.at(s3d.material(s3d.box("ram_plate", 260, 200, 44), *STEEL), z=1120)
    ram_rod = s3d.at(s3d.material(s3d.box("ram_rod", 64, 64, 420), *CHROME), z=1160)
    ram_group = s3d.group("ram_press_group", ram_plate, ram_rod)
    parts.append(s3d.joint("ram_press", ram_group, on=s3d.bbox(crossbeam, "-Z"), kind="prismatic", axis="-Z", range=(0, 220)))

    with s3d.facets(10):
        jack_body = s3d.at(s3d.material(s3d.cylinder("bottle_jack_body", 110, 220), *RED), z=1320)
        jack_piston = s3d.at(s3d.material(s3d.cylinder("bottle_jack_piston", 44, 120), *CHROME), z=1540)
        parts.extend([jack_body, jack_piston])

    return s3d.assembly("shop_20ton_hydraulic_press", *parts)
