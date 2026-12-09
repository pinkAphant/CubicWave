"""Horizontal hypersleep cryo-coffin pod with hinged glass canopy."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#D4CFC4")
TRIM = ("painted_metal", "#2B3038")
STEEL = ("steel", "#23272C")
GLASS = ("glass", "#CDE4EA")
GREEN = ("light", "#44DD66")

WIDTH = 980
LENGTH = 2150
HEIGHT = 1080


def build():
    parts = []
    # Four shock struts at z=0..180
    with s3d.facets(8):
        for sx in (-360, 360):
            for sy in (-820, 820):
                strut = s3d.at(
                    s3d.material(s3d.cylinder(f"shock_strut_{sx}_{sy}", 72, 180), *STEEL),
                    x=sx,
                    y=sy,
                    z=0,
                )
                parts.append(strut)

    # Bevelled lower chassis (z=180..520)
    chassis = s3d.at(
        s3d.material(s3d.box("coffin_chassis", WIDTH, LENGTH, 340), *CHASSIS),
        z=180,
    )
    chassis = s3d.chamfer(chassis, 24)
    parts.append(chassis)

    # Side telemetry light strips (flush on outer sides, total width 980 mm)
    for sx in (-482, 482):
        strip = s3d.at(
            s3d.material(s3d.box(f"telemetry_strip_{sx}", 16, 1400, 48), *GREEN),
            x=sx,
            z=380,
        )
        parts.append(strip)

    # Dark interior liner rim (z=520..560)
    liner = s3d.at(
        s3d.material(s3d.box("interior_liner", WIDTH - 40, LENGTH - 40, 40), *TRIM),
        z=520,
    )
    parts.append(liner)

    # Clamshell glass canopy lid (z=560..1080)
    lid_outer = s3d.at(
        s3d.material(s3d.box("canopy_glass", WIDTH - 20, LENGTH - 20, 520), *GLASS),
        z=560,
    )
    lid_outer = s3d.chamfer(lid_outer, 60)
    lid_frame = s3d.at(
        s3d.material(s3d.box("canopy_top_trim", WIDTH - 120, LENGTH - 120, 24), *TRIM),
        z=1056,
    )
    lid_group = s3d.group("coffin_lid_group", lid_outer, lid_frame)
    lid_joint = s3d.joint(
        "coffin_lid_hinge",
        lid_group,
        on=s3d.bbox(chassis, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 75),
    )
    parts.append(lid_joint)

    return s3d.assembly("cryo_horizontal_coffin_pod", *parts)
