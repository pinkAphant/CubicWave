"""Bunker HEPA inline duct scrubber unit with intake/exhaust collars and pressure gauge."""
import sand3d as s3d

METAL = ("painted_metal", "#5C646C")
STEEL = ("brushed_steel", "#969CA2")
BRASS = ("brass", "#C49A42")
DARK = ("steel", "#26282C")

W, D, H = 780, 920, 1480


def build():
    parts = []
    # Base skid plate at z=0 .. 40
    skid = s3d.at(s3d.material(s3d.box("scrubber_skid", W, D, 40), *DARK), z=0)
    parts.append(skid)

    # Main bolted steel filter box (780 x 720 x 1240 at y=+100, z=40..1280)
    box = s3d.at(s3d.material(s3d.box("filter_box", W, 720, 1240), *METAL), y=100, z=40)
    parts.append(box)

    # Top exhaust collar (300 mm dia, z=1280..1480)
    with s3d.facets(16):
        top_collar = s3d.at(
            s3d.material(s3d.cylinder("exhaust_collar", 300, 200), *STEEL),
            y=100,
            z=1280,
        )
        # Front intake collar (300 mm dia, protruding on -Y)
        front_collar = s3d.at(
            s3d.material(s3d.cylinder("intake_collar", 300, 200), *STEEL),
            y=-260,
            z=420,
            rx=90,
        )
        # Brass pressure gauge on front face
        gauge = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge", 110, 40), *BRASS),
            x=220,
            y=-260,
            z=920,
            rx=90,
        )
        parts.extend([top_collar, front_collar, gauge])

    # Side cam-latch service door on -X (x=-410..-390)
    door = s3d.at(s3d.material(s3d.box("service_door", 20, 420, 680), *STEEL), x=-380, y=100, z=220)
    latch = s3d.at(s3d.material(s3d.box("cam_latch", 16, 60, 120), *BRASS), x=-392, y=-60, z=520)
    parts.extend([door, latch])

    return s3d.assembly("airlock_hepa_duct_scrubber", *parts)
