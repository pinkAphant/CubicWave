"""Rustic slatted pine produce orchard dump bin heaped with fruit and chalkboard sign."""
import sand3d as s3d

PINE = ("pine", "#C99B63")
STEEL = ("steel", "#2F3338")
CHROME = ("chrome", "#D4DCE2")
CHALK = ("plastic", "#1E2226")
ORANGE = ("plastic", "#E06824")
RED = ("plastic", "#C43228")

SIZE = 900
BIN_H = 660


def build():
    parts = []
    # 4 recessed corner posts at z=0..660
    for px in (-410, 410):
        for py in (-410, 410):
            post = s3d.at(
                s3d.material(s3d.box(f"dump_bin_post_{px}_{py}", 60, 60, BIN_H), *PINE),
                x=px,
                y=py,
                z=0,
            )
            bracket = s3d.at(
                s3d.material(s3d.box(f"dump_bin_bracket_{px}_{py}", 68, 68, 48), *STEEL),
                x=px,
                y=py,
                z=608,
            )
            parts.extend([post, bracket])

    # Slatted pine walls (4 slats high on all 4 sides)
    for s_idx in range(4):
        sz = 120 + s_idx * 135
        for side, sx, sy, sw, sd in [
            ("front", 0, -438, SIZE, 24),
            ("back", 0, 438, SIZE, 24),
            ("left", -438, 0, 24, SIZE - 48),
            ("right", 438, 0, 24, SIZE - 48),
        ]:
            slat = s3d.at(
                s3d.material(s3d.box(f"dump_slat_{side}_{s_idx}", sw, sd, 100), *PINE),
                x=sx,
                y=sy,
                z=sz,
            )
            parts.append(slat)

    # Raised interior floor at z=520
    floor_slab = s3d.at(
        s3d.material(s3d.box("dump_bin_floor", SIZE - 60, SIZE - 60, 24), *PINE),
        z=520,
    )
    parts.append(floor_slab)

    # Heaped chunky faceted orange/red fruit spheres (facets(8))
    with s3d.facets(8):
        for ix, fx in enumerate([-240, 0, 240]):
            for iy, fy in enumerate([-240, 0, 240]):
                mat = ORANGE if (ix + iy) % 2 == 0 else RED
                fruit = s3d.at(
                    s3d.material(s3d.sphere(f"dump_fruit_{ix}_{iy}", 150), *mat),
                    x=fx,
                    y=fy,
                    z=530,
                )
                parts.append(fruit)

    # Vertical chrome sign stem + black chalkboard price card reaching z=860
    with s3d.facets(8):
        stem = s3d.at(
            s3d.material(s3d.cylinder("dump_sign_stem", 20, 260), *CHROME),
            x=340,
            y=340,
            z=540,
        )
        parts.append(stem)

    price_card = s3d.at(
        s3d.material(s3d.box("dump_price_chalkboard", 220, 16, 140), *CHALK),
        x=340,
        y=340,
        z=720,
    )
    parts.append(price_card)

    return s3d.assembly("bodega_produce_dump_bin", *parts)
