"""Wall-mounted triangular-brace steel garage tire rack holding 4 mounted wheels."""
import sand3d as s3d

STEEL = ("steel", "#32363C")
RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#C2C8CE")


def build():
    parts = []
    for side, bx in [("left", -640), ("right", 640)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_plate_{side}", 40, 28, 620), *STEEL), x=bx, y=266, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"bracket_arm_{side}", 40, 500, 32), *STEEL), x=bx, y=2, z=140))
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"gusset_strut_{side}", 28, 360, 28), *STEEL),
                x=bx, y=124, z=250, rx=34,
            )
        )

    parts.append(s3d.at(s3d.material(s3d.box("support_bar_front", 1280, 32, 32), *STEEL), y=-130, z=156))
    parts.append(s3d.at(s3d.material(s3d.box("support_bar_back", 1280, 32, 32), *STEEL), y=130, z=156))

    with s3d.facets(12):
        for i, wx in enumerate((-450, -150, 150, 450)):
            parts.append(
                s3d.at(
                    s3d.material(s3d.tube(f"wall_tire_{i}", 540, 336, 200), *RUBBER),
                    x=wx - 100, y=-10, z=350, ry=90,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"wall_rim_{i}", 348, 136), *ALU),
                    x=wx - 68, y=-10, z=350, ry=90,
                )
            )

    return s3d.assembly("garage_tire_rack_wall", *parts)
