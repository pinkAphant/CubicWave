"""Retro enameled cast-iron cheese/chocolate fondue pot on burner stand with 4 forks."""
import sand3d as s3d

POT_RED = ("painted_metal", "#EE5A24")
STEEL = ("steel", "#23262C")
FLAME = ("light", "#FF9A24")
OAK = ("oak", "#B87A44")
CHROME = ("chrome", "#D4DCE2")
CHEESE = ("foam", "#F4C542")

WIDTH = 240
DEPTH = 240
HEIGHT = 210


def build():
    parts = []
    with s3d.facets(8):
        # Tripod steel burner stand (z=0..110)
        for i, (sx, sy) in enumerate(((0, -85), (-74, 43), (74, 43))):
            leg = s3d.at(
                s3d.material(s3d.box(f"stand_leg_{i}", 14, 14, 106), *STEEL),
                x=sx,
                y=sy,
                z=0,
            )
            parts.append(leg)

        burner_ring = s3d.at(
            s3d.material(s3d.cylinder("burner_ring", 110, 16), *STEEL),
            z=94,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("burner_flame", 44, 36, d2=8), *FLAME),
            z=108,
        )
        parts.extend([burner_ring, flame])

        # Enamel cast-iron fondue pot (z=120..210)
        pot_body = s3d.at(
            s3d.material(s3d.cylinder("fondue_pot_body", 176, 74), *POT_RED),
            z=120,
        )
        pot_rim = s3d.at(
            s3d.material(s3d.torus("fondue_pot_rim", 176, 16), *POT_RED),
            z=186,
        )
        cheese_top = s3d.at(
            s3d.material(s3d.cylinder("melted_cheese_surface", 156, 12), *CHEESE),
            z=184,
        )
        parts.extend([pot_body, pot_rim, cheese_top])

        # 4 long fondue forks resting across the rim
        for i, fx in enumerate((-60, -20, 20, 60)):
            shaft = s3d.at(
                s3d.material(s3d.box(f"fondue_fork_shaft_{i}", 6, 6, 160), *CHROME),
                x=fx,
                y=40,
                z=194,
                rx=72,
            )
            handle = s3d.at(
                s3d.material(s3d.box(f"fondue_fork_handle_{i}", 14, 14, 48), *(OAK if i % 2 == 0 else CHROME)),
                x=fx,
                y=96,
                z=194,
                rx=72,
            )
            parts.extend([shaft, handle])

    return s3d.assembly("food_fondue_pot_set_forks", *parts)
