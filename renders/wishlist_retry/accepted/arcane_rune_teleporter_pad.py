"""Clockwork Rune Teleporter Pad with glowing cyan ring and copper coils."""
import sand3d as s3d

BRASS = ("brass", "#C89844")
COPPER = ("copper", "#C46E38")
CYAN = ("light", "#38E8FF")

WIDTH = 1440
DEPTH = 1440
HEIGHT = 380


def build():
    parts = []

    with s3d.facets(12):
        base = s3d.at(
            s3d.material(s3d.cylinder("pad_deck", 1440, 80), *BRASS),
            z=0,
        )
        inner_plate = s3d.at(
            s3d.material(s3d.cylinder("inner_plate", 1180, 24), *BRASS),
            z=80,
        )
        rune_ring = s3d.at(
            s3d.material(s3d.torus("rune_glow_ring", 960, 32), *CYAN),
            z=104,
        )
        parts.extend([base, inner_plate, rune_ring])

        # Four corner copper coils reaching z=380
        for i in range(4):
            import math
            ang = math.radians(45 + i * 90)
            cx = int(round(520 * math.cos(ang)))
            cy = int(round(520 * math.sin(ang)))
            with s3d.facets(6):
                coil = s3d.at(
                    s3d.material(s3d.cylinder(f"copper_coil_{i}", 120, 276), *COPPER),
                    x=cx,
                    y=cy,
                    z=104,
                )
                cap = s3d.at(
                    s3d.material(s3d.sphere(f"coil_cap_{i}", 100), *CYAN),
                    x=cx,
                    y=cy,
                    z=280,
                )
                parts.extend([coil, cap])

    return s3d.assembly("arcane_rune_teleporter_pad", *parts)
