"""Wheeled carnival sweet-corn roaster trailer with rotating rotisserie drum."""
import sand3d as s3d

RED = ("painted_metal", "#C82228")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#282C32")
CHROME = ("chrome", "#C8D0D8")
CORN = ("plastic", "#FFE048")


def build():
    parts = []
    # Twin rubber tires at z=0
    with s3d.facets(10):
        for sx in (-1, 1):
            tire = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_tire_{sx}", 320, 90), *RUBBER),
                x=sx * 530,
                y=180,
                z=160,
                ry=90,
            )
            parts.append(tire)

    # Red steel chassis frame at z=120..220
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1060, 1120, 100), *RED), z=120)
    parts.append(chassis)

    # Steel firebox housing at z=220..620
    firebox = s3d.at(s3d.material(s3d.box("firebox_housing", 960, 960, 400), *STEEL), z=220)
    parts.append(firebox)

    # Rotating chrome mesh rotisserie drum at z=620..1020
    with s3d.facets(10):
        drum = s3d.at(
            s3d.material(s3d.cylinder("rotisserie_drum", 400, 920), *CHROME),
            x=-460,
            z=820,
            ry=90,
        )
    drum_grp = s3d.group("drum_spin_group", drum)
    parts.append(s3d.joint("drum_spin", drum_grp, on=s3d.bbox(firebox, "+Z"), kind="revolute", axis="X", range=(0, 360)))

    # Yellow plastic corn ears on top of firebox
    with s3d.facets(6):
        for i, cx in enumerate((-280, -100, 80, 260)):
            ear = s3d.at(
                s3d.material(s3d.cylinder(f"corn_ear_{i}", 64, 160), *CORN),
                x=cx,
                y=-240,
                z=620,
            )
            parts.append(ear)

    return s3d.assembly("sd_corn_roaster_trailer_rotisserie_drum", *parts)
