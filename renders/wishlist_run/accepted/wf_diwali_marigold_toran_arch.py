"""Doorway marigold & mango-leaf toran garland with brass bells."""
import sand3d as s3d

ORANGE = ("plastic", "#F58A14")
YELLOW = ("plastic", "#F5C828")
GREEN = ("leaf", "#2F6E38")
BRASS = ("brass", "#D6A84A")

WIDTH = 1400
DEPTH = 120
HEIGHT = 480


def build():
    parts = []
    # Top horizontal garland bar at z=440..480
    top_bar = s3d.at(
        s3d.material(s3d.box("toran_top_bar", WIDTH, 24, 40), *ORANGE),
        y=0,
        z=HEIGHT - 40,
    )
    parts.append(top_bar)

    # 7 hanging swags across the width
    with s3d.facets(6):
        for i in range(7):
            sx = -600 + i * 200
            drop = 220 if i % 2 == 0 else 160
            # Hanging stem
            stem = s3d.at(
                s3d.material(s3d.cylinder(f"toran_stem_{i}", 12, drop), *GREEN),
                x=sx,
                y=0,
                z=HEIGHT - 40 - drop,
            )
            # Marigold flower head
            flower = s3d.at(
                s3d.material(s3d.sphere(f"marigold_{i}", 76), *(ORANGE if i % 2 == 0 else YELLOW)),
                x=sx,
                y=0,
                z=HEIGHT - 40 - drop - 38,
            )
            # Brass bell on alternating swags
            if i % 2 == 1:
                bell = s3d.at(
                    s3d.material(s3d.cone(f"brass_bell_{i}", 44, 48, d2=16), *BRASS),
                    x=sx,
                    y=0,
                    z=HEIGHT - 40 - drop - 48,
                )
                parts.append(bell)
            parts.extend([stem, flower])

    # Green leaf pendants along top bar
    for i in range(6):
        lx = -500 + i * 200
        leaf = s3d.at(
            s3d.material(s3d.box(f"mango_leaf_{i}", 48, 16, 64), *GREEN),
            x=lx,
            y=0,
            z=HEIGHT - 104,
        )
        parts.append(leaf)

    return s3d.assembly("wf_diwali_marigold_toran_arch", *parts)
