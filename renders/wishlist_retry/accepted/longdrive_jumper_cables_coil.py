"""Coiled heavy-duty jumper cables with four copper jaw alligator clamps."""
import sand3d as s3d

RUBBER_RED = ("rubber", "#C82824")
RUBBER_BLACK = ("rubber", "#222428")
COPPER = ("copper", "#B86E3C")

DIAMETER = 320
HEIGHT = 90


def build():
    parts = []
    # Twin coiled rubber cables seated at z=0 (outer diameter 320 mm)
    with s3d.facets(10):
        red_coil = s3d.at(
            s3d.material(s3d.torus("jumper_cable_red_coil", 280, 20), *RUBBER_RED),
            z=10,
        )
        black_coil = s3d.at(
            s3d.material(s3d.torus("jumper_cable_black_coil", 280, 20), *RUBBER_BLACK),
            z=36,
        )
        parts.extend([red_coil, black_coil])

    # Four copper jaw alligator clamps (2 per cable end)
    with s3d.facets(8):
        for idx, (cx, cy, mat) in enumerate([
            (130, -20, RUBBER_RED),
            (130, 20, RUBBER_BLACK),
            (-130, -20, RUBBER_RED),
            (-130, 20, RUBBER_BLACK),
        ]):
            clamp = s3d.at(
                s3d.material(s3d.cylinder(f"jumper_clamp_{idx}", 24, 48), *COPPER),
                x=cx,
                y=cy,
                z=42,
                ry=90 if cx > 0 else -90,
            )
            parts.append(clamp)

    return s3d.assembly("longdrive_jumper_cables_coil", *parts)
