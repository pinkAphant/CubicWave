"""Stainless laboratory containment glovebox with sloped glass front and airlock."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
BRUSHED = ("brushed_steel", "#9EA4AA")
GLASS = ("glass", "#CDE4EA")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    # Four-leg stand (1250 x 780 x 680)
    for lx in (-585, 585):
        for ly in (-350, 350):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{lx}_{ly}", 80, 80, 680), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_shelf", 1170, 700, 36), *STEEL), z=220))

    # Sealed chamber (1120 x 620 x 840 at z=680..1520)
    chamber = s3d.at(s3d.material(s3d.box("chamber_body", 1120, 620, 840), *BRUSHED), z=680)
    parts.append(chamber)

    # Sloped glass viewing front (inset 20 mm from front face)
    glass_pane = s3d.at(s3d.material(s3d.box("sloped_front", 920, 24, 520), *GLASS), y=-302, z=860, rx=-12)
    parts.append(glass_pane)

    # Twin rubber arm-port collars on front face
    with s3d.facets(12):
        for px in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arm_port_{px}", 220, 60), *RUBBER), x=px, y=-310, z=920, rx=90))

        # Side airlock transfer cylinder (reaches x=+625 -> total width 1250 mm)
        parts.append(s3d.at(s3d.material(s3d.cylinder("airlock_cyl", 240, 320), *BRUSHED), x=465, y=120, z=920, ry=90))

    return s3d.assembly("hazmat_containment_glovebox", *parts)
