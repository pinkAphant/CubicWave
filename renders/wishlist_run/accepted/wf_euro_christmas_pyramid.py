"""4-tier German wooden Christmas pyramid carousel with 6 candle holders and top fan."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
WALNUT = ("walnut", "#5E3A20")
CANDLE = ("light", "#FFAA33")
FLAME = ("light", "#FFE45E")

WIDTH = 640
DEPTH = 640
HEIGHT = 1380


def build():
    parts = []
    with s3d.facets(8):
        # Hexagonal walnut base plinth seated at z=0
        base_plinth = s3d.at(
            s3d.material(s3d.cylinder("pyramid_base_plinth", 420, 60), *WALNUT),
            z=0,
        )
        parts.append(base_plinth)

        # 6 pine corner posts (z=60..1180)
        for i in range(6):
            import math
            ang = math.radians(i * 60)
            px = int(round(180 * math.cos(ang)))
            py = int(round(180 * math.sin(ang)))
            post = s3d.at(
                s3d.material(s3d.cylinder(f"tower_post_{i}", 32, 1120), *PINE),
                x=px,
                y=py,
                z=60,
            )
            parts.append(post)

        # 4 hexagonal pine tier decks (z=320, 560, 800, 1040)
        for t_idx, tz in enumerate((320, 560, 800, 1040)):
            deck = s3d.at(
                s3d.material(s3d.cylinder(f"tier_deck_{t_idx}", 440, 24), *PINE),
                z=tz,
            )
            parts.append(deck)

        # 6 candle holders + glowing flames on tier 0 (z=344)
        for i in range(6):
            import math
            ang = math.radians(i * 60)
            cx = int(round(150 * math.cos(ang)))
            cy = int(round(150 * math.sin(ang)))
            holder = s3d.at(
                s3d.material(s3d.cylinder(f"candle_holder_{i}", 44, 48), *WALNUT),
                x=cx,
                y=cy,
                z=344,
            )
            flame = s3d.at(
                s3d.material(s3d.cone(f"candle_flame_{i}", 24, 44, d2=8), *FLAME),
                x=cx,
                y=cy,
                z=392,
            )
            parts.extend([holder, flame])

        # Top walnut crown cap (z=1180..1220)
        crown_cap = s3d.at(
            s3d.material(s3d.cylinder("pyramid_crown_cap", 460, 40), *WALNUT),
            z=1180,
        )
        parts.append(crown_cap)

        # Top angled fan blades (z=1220..1380)
        for i in range(4):
            blade = s3d.at(
                s3d.material(s3d.box(f"fan_blade_{i}", 280, 48, 16), *PINE),
                z=1290,
                rz=i * 90,
                ry=20,
            )
            parts.append(blade)

    return s3d.assembly("wf_euro_christmas_pyramid", *parts)
