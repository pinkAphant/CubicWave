"""Countertop stainless soft-serve ice cream dispenser with twin swirl handles."""
import sand3d as s3d

STEEL = ("brushed_steel", "#D0D6DC")
DARK = ("plastic", "#23262C")
OAK = ("oak", "#C6935A")
SNOW = ("snow", "#F6F4EC")


def build():
    parts = []
    # Countertop drip tray at z=0..24
    parts.append(s3d.at(s3d.material(s3d.box("drip_tray", 380, 560, 24), *STEEL), z=0))
    # Main brushed-steel dispenser body at z=24..620
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_body", 340, 480, 596), *STEEL), z=24))
    # 3 dark plastic pull levers on front (-Y)
    for i, lx in enumerate((-90, 0, 90)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pull_lever_{i}", 24, 48, 120), *DARK), x=lx, y=-260, z=180))
    # Twin ice cream swirl cones + snow cones on top
    with s3d.facets(8):
        for i, cx in enumerate((-80, 80)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"swirl_cone_{i}", 76, 110, d2=16), *OAK), x=cx, y=-120, z=620))
            parts.append(s3d.at(s3d.material(s3d.cone(f"snow_swirl_{i}", 68, 70, d2=10), *SNOW), x=cx, y=-120, z=730))

    return s3d.assembly("food_soft_serve_machine_counter", *parts)
