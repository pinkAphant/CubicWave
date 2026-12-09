"""Fluted brass ribbed barrel vape pen seated at z=0 with alternating rubber grip rings, glass tank sleeve, and wide-bore tip."""
import sand3d as s3d

BRASS = ("brass", "#B8903C")
RUBBER = ("rubber", "#222529")
GLASS = ("glass", "#D6EDF4")

DIAMETER = 24
HEIGHT = 132


def build():
    parts = []
    with s3d.facets(12):
        # Fluted brass ribbed barrel battery body (z=0..76)
        barrel = s3d.at(s3d.material(s3d.cylinder("brass_barrel_body", 24, 76), *BRASS), z=0)
        parts.append(barrel)

        # Alternating rubber grip rings (z=18..62)
        for idx, rz in enumerate((18, 32, 46)):
            ring = s3d.at(s3d.material(s3d.cylinder(f"rubber_grip_ring_{idx}", 24, 8), *RUBBER), z=rz)
            parts.append(ring)

        # Glass tank sleeve (z=76..112)
        tank = s3d.at(s3d.material(s3d.cylinder("glass_tank_sleeve", 22, 36), *GLASS), z=76)
        parts.append(tank)

        # Wide-bore brass tip (z=112..132)
        tip = s3d.at(s3d.material(s3d.tube("wide_bore_tip", 22, 12, 20), *BRASS), z=112)
        parts.append(tip)

    return s3d.assembly("vape_pen_ribbed_barrel", *parts)
