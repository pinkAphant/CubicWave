"""Freestanding hexagonal timber wedding arbor with asymmetrical pampas sprays."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
LEAF = ("leaf", "#E8C8D4")
PINE = ("pine", "#D6B882")

WIDTH = 2400
DEPTH = 520
HEIGHT = 2450


def build():
    parts = []
    # Six chamfered oak beams forming a freestanding hexagon (2400 x 520 x 2450)
    with s3d.facets(6):
        for side, sx in [("left", -1), ("right", 1)]:
            post = s3d.at(
                s3d.material(s3d.cylinder(f"hex_oak_post_{side}", 120, 1320), *OAK),
                x=sx * 1140,
                y=0,
                z=0,
            )
            parts.append(post)

        # Angled lower side beams (z=1280..1820)
        for side, sx in [("left", -1), ("right", 1)]:
            lower = s3d.at(
                s3d.material(s3d.cylinder(f"hex_oak_lower_{side}", 100, 720), *OAK),
                x=sx * 1140,
                y=0,
                z=1280,
                ry=sx * 42,
            )
            parts.append(lower)

        # Angled upper roof beams meeting at z=2450
        for side, sx in [("left", -1), ("right", 1)]:
            upper = s3d.at(
                s3d.material(s3d.cylinder(f"hex_oak_upper_{side}", 100, 720), *OAK),
                x=sx * 620,
                y=0,
                z=1820,
                ry=sx * 42,
            )
            parts.append(upper)

        # Top hexagonal crown beam (z=2350..2450)
        crown = s3d.at(
            s3d.material(s3d.cylinder("hex_oak_crown", 100, 1240), *OAK),
            x=-620,
            y=0,
            z=2400,
            ry=90,
        )
        parts.append(crown)

    # Asymmetrical leaf and pine pampas grass sprays on left post
    with s3d.facets(6):
        for i in range(4):
            spray = s3d.at(
                s3d.material(s3d.cone(f"pampas_spray_{i}", 90, 340, d2=20), *(LEAF if i % 2 == 0 else PINE)),
                x=-1140 + (i - 1) * 45,
                y=-60 - i * 15,
                z=1180 + i * 30,
                rx=-25 - i * 8,
            )
            parts.append(spray)

    return s3d.assembly("sd_wedding_arch_hexagonal_boho_wood", *parts)
