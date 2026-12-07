"""Commercial 6-burner heavy gas restaurant range (920x840x1460 mm).

Stainless chassis on legs, hollowed oven chamber with racks and drop-down insulated
door (oven_door_hinge), 6 cast burner grates with red/black knobs, riser backguard
with salamander overshelf.
"""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("painted_metal", "#2A2E33")
CHROME = ("chrome", "#DCE2E8")
RED = ("painted_metal", "#C8282A")


def build():
  with s3d.facets(10):
    parts = []
    n = 0
    for x in (-380, 380):
        for y in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.cylinder("range_leg_%d" % n, 60, 156), *STEEL), x=x, y=y, z=0))
            n += 1

    chassis = s3d.at(s3d.material(s3d.box("range_chassis", 920, 840, 560), *STEEL), z=146)
    chassis = s3d.cut(chassis, s3d.at(s3d.box("oven_cavity", 660, 750, 480), y=-50, z=190))
    chassis = s3d.cut(chassis, s3d.at(s3d.box("panel_recess", 916, 30, 78), y=-420, z=621))
    parts.append(chassis)
    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 916, 20, 78), *STEEL), y=-405, z=621))

    parts.append(s3d.at(s3d.material(s3d.box("oven_liner", 640, 720, 14), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("oven_rack_a", 664, 500, 16), *CHROME), y=-60, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("oven_rack_b", 664, 500, 16), *CHROME), y=-60, z=520))

    slab = s3d.at(s3d.material(s3d.box("oven_door", 650, 60, 420), *STEEL), y=-386, z=240)
    pull = s3d.at(s3d.material(s3d.cylinder("oven_pull_handle", 30, 560), *CHROME), y=-403, z=650, rz=90)
    s3d.joint("oven_door_hinge", slab, on=s3d.bbox(chassis, "-Y-Z"), kind="revolute", axis="X", range=(0, 90))
    parts += [slab, pull]

    parts.append(s3d.at(s3d.material(s3d.box("cooktop_deck", 916, 840, 80), *STEEL), z=700))
    k = 0
    for x in (-260, 0, 260):
        for y in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.cylinder("burner_grate_%d" % k, 200, 60), *DARK), x=x, y=y, z=780))
            parts.append(s3d.at(s3d.material(s3d.box("grate_arm_a_%d" % k, 240, 30, 30), *DARK), x=x, y=y, z=820))
            parts.append(s3d.at(s3d.material(s3d.box("grate_arm_b_%d" % k, 30, 240, 30), *DARK), x=x, y=y, z=822))
            parts.append(s3d.at(s3d.material(s3d.cylinder("burner_cap_%d" % k, 110, 34), *DARK), x=x, y=y, z=812))
            k += 1

    for i, x in enumerate((-330, -198, -66, 66, 198, 330)):
        parts.append(s3d.at(s3d.material(s3d.cylinder("control_knob_%d" % i, 50, 50), *(RED if i % 2 else DARK)),
                            x=x, y=-368, z=665, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("riser_backguard", 916, 120, 684), *STEEL), y=360, z=776))
    parts.append(s3d.at(s3d.material(s3d.box("salamander_shelf", 900, 360, 40), *STEEL), y=130, z=1414))

    return s3d.assembly("diner_range_6burner_oven", *parts)
