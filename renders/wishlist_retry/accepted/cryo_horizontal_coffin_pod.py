"""Horizontal hypersleep cryo-coffin pod with hinged glass canopy lid."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#D4CFC4")
TRIM = ("painted_metal", "#23282D")
STEEL = ("brushed_steel", "#AEB6BE")
GLASS = ("glass", "#CDE4EA")
GREEN = ("light", "#44DD66")


def build():
    parts = []
    # Four shock struts at z=0
    for sx in (-360, 360):
        for sy in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"shock_strut_{sx}_{sy}", 90, 90, 260), *STEEL), x=sx, y=sy, z=0))

    # Lower chassis (980 x 2150 x 320 at z=260..580)
    chassis = s3d.at(s3d.material(s3d.box("coffin_chassis", 980, 2150, 320), *CHASSIS), z=260)
    parts.append(chassis)

    # Side green telemetry strips
    for sx in (-494, 494):
        parts.append(s3d.at(s3d.material(s3d.box(f"telemetry_strip_{sx}", 12, 1700, 48), *GREEN), x=sx, z=420))

    # Inner dark mattress pad
    parts.append(s3d.at(s3d.material(s3d.box("mattress_pad", 860, 1960, 60), *TRIM), z=580))

    # Hinged clamshell glass canopy lid (z=640..1080)
    lid_frame = s3d.at(s3d.material(s3d.box("canopy_rim", 940, 2060, 40), *CHASSIS), z=640)
    lid_glass = s3d.at(s3d.material(s3d.box("canopy_glass", 820, 1920, 400), *GLASS), z=680)
    lid_group = s3d.group("coffin_lid_group", lid_frame, lid_glass)

    lid_joint = s3d.joint(
        "coffin_lid_hinge",
        lid_group,
        on=s3d.bbox(chassis, "+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 75),
    )
    parts.append(lid_joint)

    return s3d.assembly("cryo_horizontal_coffin_pod", *parts)
