"""Four-tier rotating capsule vending tower with clear hoppers and coin-mech rings."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
GLASS = ("glass", "#D8EEF4")
RED = ("painted_metal", "#C43228")
CAPSULE = ("glossy_plastic", "#F2C438")

WIDTH = 420
DEPTH = 420
HEIGHT = 1520


def build():
    parts = []
    # Heavy cross-base at z=0 (420 x 420 x 60)
    base_x = s3d.at(s3d.material(s3d.box("base_cross_x", 420, 120, 60), *STEEL), x=0, y=0, z=0)
    base_y = s3d.at(s3d.material(s3d.box("base_cross_y", 120, 420, 60), *STEEL), x=0, y=0, z=0)
    parts.extend([base_x, base_y])

    # Central steel spine column (z=60..1460)
    with s3d.facets(8):
        spine = s3d.at(s3d.material(s3d.cylinder("center_spine", 64, 1400), *STEEL), x=0, y=0, z=60)
        parts.append(spine)

    # Four stacked clear octagonal glass hoppers separated by red coin-mech rings
    with s3d.facets(8):
        for i in range(4):
            ring_z = 60 + i * 350
            hopper_z = ring_z + 40
            ring = s3d.at(s3d.material(s3d.cylinder(f"coin_mech_ring_{i}", 240, 40), *RED), x=0, y=0, z=ring_z)
            hopper = s3d.at(s3d.material(s3d.cylinder(f"glass_hopper_{i}", 220, 270), *GLASS), x=0, y=0, z=hopper_z)
            capsule = s3d.at(s3d.material(s3d.sphere(f"capsule_{i}", 110), *CAPSULE), x=0, y=0, z=hopper_z + 80)
            parts.extend([ring, hopper, capsule])

    # Top steel cap at z=1460..1520
    with s3d.facets(8):
        top_cap = s3d.at(s3d.material(s3d.cylinder("top_cap", 260, 60), *STEEL), x=0, y=0, z=1460)
        parts.append(top_cap)

    return s3d.assembly("arcade_capsule_vending_tower", *parts)
