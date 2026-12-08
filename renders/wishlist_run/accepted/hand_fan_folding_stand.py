"""Bamboo and red fabric pleated folding hand fan in a slotted oak desk block."""
import math
import sand3d as s3d

OAK = ("oak", "#8F6438")
BAMBOO = ("oak", "#C99A58")
FABRIC = ("fabric", "#D94248")


def build():
    parts = []
    with s3d.facets(16):
        # Slotted oak desk block seated at z=0
        block = s3d.at(
            s3d.material(s3d.box("oak_desk_block", 110, 65, 28), *OAK),
            x=0,
            y=0,
            z=0,
        )
        parts.append(block)

        # 12 bamboo ribs fanning out from the pivot pin
        for i in range(12):
            deg = -66 + i * 12
            rad = math.radians(deg)
            rib_len = 142 if i in (0, 11) else 136
            rib = s3d.at(
                s3d.material(s3d.box(f"bamboo_rib_{i}", 8, 10, rib_len), *BAMBOO),
                x=0,
                y=0,
                z=24,
                ry=deg,
            )
            parts.append(rib)

        # Red fabric pleated fan leaf spanning the outer ribs
        leaf_pts = [(0, 24)]
        for i in range(12):
            deg = -66 + i * 12
            rad = math.radians(deg)
            r = 128
            leaf_pts.append((round(r * math.sin(rad)), round(24 + r * math.cos(rad))))
        leaf = s3d.at(
            s3d.material(s3d.extrude("red_fabric_leaf", s3d.poly(leaf_pts), 10), *FABRIC),
            y=5,
            rx=90,
        )
        parts.append(leaf)

        # Brass pivot pin connecting block to ribs
        pin = s3d.at(
            s3d.material(s3d.cylinder("brass_pivot_pin", 18, 24), "brass", "#D8A84E"),
            x=0,
            y=0,
            z=20,
        )
        parts.append(pin)

    return s3d.assembly("hand_fan_folding_stand", *parts)
