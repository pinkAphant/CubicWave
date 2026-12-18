"""Rooftop industrial copper_patina bulkhead hatch with real access door."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
STEEL = ("steel", "#454B52")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    # Base flashing curb seated at z=0
    curb = s3d.at(s3d.material(s3d.box("bulkhead_curb", 1300, 1450, 120), *BRONZE), z=0)
    parts.append(curb)

    # Sloped rooftop stair bulkhead housing (120..1380)
    with s3d.facets(8):
        shell_raw = s3d.box("bulkhead_shell", 1180, 1320, 1260)
        shell = s3d.shell(shell_raw, 60, open="+Z")
        shell = s3d.at(s3d.material(shell, *COPPER), z=120)
        parts.append(shell)

        # Sloped copper roof cap
        roof = s3d.at(s3d.material(s3d.box("bulkhead_roof", 1260, 1400, 80), *COPPER), z=1380)
        parts.append(roof)

        # Real steel access door + brass handle
        door = s3d.at(s3d.material(s3d.box("access_door", 760, 44, 1120), *STEEL), y=-670, z=140)
        handle = s3d.at(s3d.material(s3d.box("door_handle", 32, 48, 140), *BRASS), x=280, y=-700, z=680)
        parts.extend([door, handle])

    return s3d.assembly("roof_cop_bulkhead_hatch", *parts)
