"""Retro-futuristic atomic bubble-top coupe with hinged canopy and turbine exhaust."""
import sand3d as s3d

TEAL = ("painted_metal", "#2A7C82")
CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#D8F4FA")
RUBBER = ("rubber", "#1E2024")
CYAN = ("light", "#48E8FF")

WHEEL_D = 620
WHEEL_W = 220


def _wheel(name, x, y):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *RUBBER),
                      x=x - WHEEL_W // 2, y=y, z=WHEEL_D // 2, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 340, WHEEL_W + 20), *CHROME),
                     x=x - WHEEL_W // 2 - 10, y=y, z=WHEEL_D // 2, ry=90)
    return [tire, hub]


def build():
    parts = []
    # Torpedo fuselage (1820 wide) + chrome side skirts reaching x=+-970
    body = s3d.at(s3d.material(s3d.box("torpedo_fuselage", 1820, 4900, 480), *TEAL), z=220)
    parts.append(body)
    for sx, tag in ((-1, "l"), (1, "r")):
        skirt = s3d.at(s3d.material(s3d.box(f"side_skirt_{tag}", 100, 2600, 160), *CHROME),
                       x=sx * 920, y=0, z=220)
        parts.append(skirt)

    # Skirted wheel wells + 14-facet wheels
    for sx, tag in ((-1, "l"), (1, "r")):
        for sy, y, wtag in ((-1, -1520, "f"), (1, 1520, "r")):
            arch = s3d.at(s3d.material(s3d.box(f"wheel_arch_{tag}{wtag}", 120, 760, 420), *TEAL),
                          x=sx * 850, y=y, z=220)
            parts.append(arch)
            parts.extend(_wheel(f"wheel_{tag}{wtag}", sx * 820, y))

    # Rear turbine exhaust cone with glowing cyan core
    with s3d.facets(14):
        cone = s3d.at(s3d.material(s3d.cone("turbine_cone", 420, 340, d2=120), *CHROME),
                      y=2450, z=460, rx=-90)
        core = s3d.at(s3d.material(s3d.cylinder("turbine_core", 180, 60), *CYAN),
                      y=2760, z=460, rx=-90)
    parts.extend([cone, core])

    # Front chrome spear nose
    nose = s3d.at(s3d.material(s3d.box("chrome_nose", 320, 260, 120), *CHROME), y=-2480, z=420)
    parts.append(nose)

    # Hinged glass bubble canopy (top at z=1340)
    canopy_frame = s3d.at(s3d.material(s3d.box("canopy_frame", 1180, 1720, 60), *CHROME), y=-100, z=700)
    canopy_glass = s3d.at(s3d.material(s3d.box("canopy_glass", 1100, 1620, 580), *GLASS), y=-100, z=760)
    canopy = s3d.group("canopy_group", canopy_frame, canopy_glass)
    parts.append(s3d.joint("canopy_hinge", canopy, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    return s3d.assembly("roadtrip_nuclear_atomic_coupe", *parts)
