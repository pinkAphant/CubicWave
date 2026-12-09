"""High-output automotive alternator with vented clamshell housing and ribbed pulley."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D6")
COPPER = ("copper", "#B86E3C")
STEEL = ("steel", "#32363C")
BLACK = ("plastic", "#22252A")


def build():
    parts = []
    # Mounting ears seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"mount_ear_{sx}", 36, 64, 24), *ALU), x=sx * 92, y=0, z=0))

    with s3d.facets(12):
        # Vented clamshell housing (d=220)
        housing = s3d.at(s3d.material(s3d.cylinder("alternator_housing", 220, 140), *ALU), y=70, z=110, rx=90)
        parts.append(housing)

        # Copper stator windings visible in slots
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"stator_slot_{i}", 24, 120, 24), *COPPER), x=-75 + i * 30, y=0, z=204))

        # Multi-ribbed steel pulley on front (-Y)
        pulley = s3d.at(s3d.material(s3d.cylinder("steel_pulley", 76, 36), *STEEL), y=-70, z=110, rx=90)
        parts.append(pulley)
        for py in (-78, -92):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pulley_rib_{py}", 84, 8), *STEEL), y=py, z=110, rx=90))

    return s3d.assembly("part_alternator_pulley_unit", *parts)
