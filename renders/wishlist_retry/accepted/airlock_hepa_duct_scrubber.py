"""Bunker HEPA inline duct scrubber unit with intake/exhaust collars."""
import sand3d as s3d

PAINTED = ("painted_metal", "#5C646C")
STEEL = ("brushed_steel", "#969CA2")
BRASS = ("brass", "#C49A42")
DARK = ("steel", "#2A2E34")

WIDTH = 780
DEPTH = 920
HEIGHT = 1480


def build():
    parts = []
    # Main bolted steel filter box (680 x 680 x 1320 at z=0)
    box = s3d.at(s3d.material(s3d.box("scrubber_box", 680, 680, 1320), *PAINTED), x=0, y=0, z=0)
    parts.append(box)

    # Circular brushed_steel intake/exhaust collars (300 mm dia) on top
    with s3d.facets(16):
        for cx in (-170, 170):
            collar = s3d.at(s3d.material(s3d.cylinder(f"collar_{cx}", 300, 160), *STEEL), x=cx, y=0, z=1320)
            parts.append(collar)

    # Side cam-latch service door on -Y face
    door = s3d.at(s3d.material(s3d.box("service_door", 420, 24, 760), *DARK), x=0, y=-344, z=180)
    latch = s3d.at(s3d.material(s3d.box("cam_latch", 40, 20, 80), *BRASS), x=160, y=-360, z=560)
    parts.extend([door, latch])

    # Brass pressure gauge on +X face
    with s3d.facets(16):
        gauge = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge", 110, 40), *BRASS),
            x=340, y=-180, z=960, ry=90,
        )
        parts.append(gauge)

    return s3d.assembly("airlock_hepa_duct_scrubber", *parts)
