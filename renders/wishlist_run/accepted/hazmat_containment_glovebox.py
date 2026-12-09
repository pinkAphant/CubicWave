"""Stainless laboratory containment glovebox with sloped glass front and airlock."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
BRUSHED = ("brushed_steel", "#9EA4AA")
GLASS = ("glass", "#CDE4EA")
RUBBER = ("rubber", "#222426")

W, D, H = 1250, 780, 1520


def build():
    parts = []
    # Four-leg stand (z=0..420)
    for sx in (-540, 540):
        for sy in (-310, 310):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 60, 60, 420), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_shelf", 1140, 620, 40), *STEEL), z=200))

    # Sealed chamber (z=420..1520)
    chamber = s3d.at(s3d.material(s3d.box("chamber_body", 1150, 680, 1100), *BRUSHED), z=420)
    chamber = s3d.cut(chamber, s3d.at(s3d.box("chamber_cavity", 1050, 600, 1000), z=470))
    parts.append(chamber)
    parts.append(s3d.at(s3d.material(s3d.box("chamber_roof", 1150, 680, 40), *BRUSHED), z=1480))

    # Sloped glass viewing front
    parts.append(s3d.at(s3d.material(s3d.box("viewing_glass", 1000, 20, 700), *GLASS), y=-350, z=620, rx=8))
    parts.append(s3d.at(s3d.material(s3d.box("glass_frame_top", 1060, 40, 60), *STEEL), y=-350, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("glass_frame_bot", 1060, 40, 60), *STEEL), y=-350, z=560))

    # Twin rubber arm-port collars on front face
    with s3d.facets(12):
        for sx in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.tube(f"arm_port_{sx}", 220, 170, 60), *RUBBER), x=sx, y=-340, z=820, rx=90))

    # Side airlock transfer cylinder
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("airlock_cylinder", 300, 420), *BRUSHED), x=575, z=700, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("airlock_cap", 320, 40), *STEEL), x=965, z=700, ry=90))

    return s3d.assembly("hazmat_containment_glovebox", *parts)
