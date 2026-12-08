"""Large-aperture birdwatching binoculars mounted on an aluminum tripod."""
import sand3d as s3d

RUBBER = ("rubber", "#1F5E3B")
GLASS = ("glass", "#38B6FF")
ALU = ("aluminium", "#23262C")
BRASS = ("brass", "#D8A84E")

WIDTH = 680
DEPTH = 680
HEIGHT = 1460


def build():
    parts = []
    # Aluminum fluid-head tripod (680 x 680 x 1080 mm)
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-280, -280), (280, -280), (0, 320)]):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 28, 1120), *ALU),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

        hub = s3d.at(
            s3d.material(s3d.cylinder("tripod_hub", 120, 140), *ALU),
            x=0,
            y=0,
            z=1020,
        )
        head = s3d.at(
            s3d.material(s3d.box("fluid_head", 140, 140, 80), *ALU),
            x=0,
            y=0,
            z=1160,
        )
        parts.extend([hub, head])

    # Armored binocular barrels (z = 1240..1460)
    with s3d.facets(8):
        for side, sx in [("left", -110), ("right", 110)]:
            barrel = s3d.at(
                s3d.material(s3d.cylinder(f"binoc_barrel_{side}", 140, 220), *RUBBER),
                x=sx,
                y=110,
                z=1350,
                rx=90,
            )
            obj_lens = s3d.at(
                s3d.material(s3d.cylinder(f"objective_lens_{side}", 124, 16), *GLASS),
                x=sx,
                y=-104,
                z=1350,
                rx=90,
            )
            parts.extend([barrel, obj_lens])

    bridge = s3d.at(
        s3d.material(s3d.box("binoc_bridge", 240, 120, 80), *RUBBER),
        x=0,
        y=0,
        z=1310,
    )
    parts.append(bridge)

    return s3d.assembly("hobby_binoculars_tripod_birding", *parts)
