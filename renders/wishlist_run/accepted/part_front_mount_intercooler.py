"""Front-mount bar-and-plate intercooler with cast end tanks and silicone boots."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#222428")

W, D, H = 880, 180, 420


def build():
    parts = []
    # Finned aluminium core (760 x 120 x 340)
    core = s3d.at(s3d.material(s3d.box("intercooler_core", 760, 120, 340), *ALU), z=40)
    parts.append(core)
    for i in range(11):
        fin = s3d.at(s3d.material(s3d.box(f"core_fin_{i}", 10, 140, 320), *ALU), x=-340 + i * 68, z=50)
        parts.append(fin)

    # Welded cast end-tanks (left & right)
    with s3d.facets(10):
        for side, tx in [("left", -400), ("right", 400)]:
            tank = s3d.at(s3d.material(s3d.box(f"end_tank_{side}", 80, 180, 420), *ALU), x=tx, z=0)
            parts.append(tank)

    # Angled charge-pipe outlets & rubber silicone coupler boots
    with s3d.facets(10):
        for side, tx in [("left", -400), ("right", 400)]:
            boot = s3d.at(s3d.material(s3d.cylinder(f"silicone_boot_{side}", 96, 110), *RUBBER), x=tx, y=-80, z=210, rx=90)
            parts.append(boot)

    return s3d.assembly("part_front_mount_intercooler", *parts)
