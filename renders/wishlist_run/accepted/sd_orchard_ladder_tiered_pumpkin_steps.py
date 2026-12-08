"""Four-step folding ladder plant & pumpkin stand seated at z=0."""
import sand3d as s3d

SAGE = ("painted_metal", "#3E563C")
LEAF = ("leaf", "#D88C24")
PUMPKIN = ("plastic", "#E66A1E")
POT = ("ceramic", "#8C4230")

WIDTH = 720
DEPTH = 680
HEIGHT = 1340


def build():
    parts = []
    # Twin A-frame side rails (x = +/-340)
    for side, sx in [("left", -340), ("right", 340)]:
        for end, sy in [("front", -280), ("back", 280)]:
            leg = s3d.at(
                s3d.material(s3d.box(f"ladder_leg_{side}_{end}", 40, 40, 1340), *SAGE),
                x=sx,
                y=sy,
                z=0,
            )
            parts.append(leg)

    # 4 treads with potted mums and pumpkins
    for i in range(4):
        tz = 260 + i * 280
        tread = s3d.at(
            s3d.material(s3d.box(f"ladder_tread_{i}", WIDTH - 40, 180, 28), *SAGE),
            x=0,
            y=-190 + i * 20,
            z=tz,
        )
        parts.append(tread)

        # Potted mum on left tread
        with s3d.facets(8):
            pot = s3d.at(
                s3d.material(s3d.cone(f"mum_pot_{i}", 110, 110, d2=140), *POT),
                x=-220,
                y=-190 + i * 20,
                z=tz + 28,
            )
            mum = s3d.at(
                s3d.material(s3d.sphere(f"mum_bloom_{i}", 150), *LEAF),
                x=-220,
                y=-190 + i * 20,
                z=tz + 128,
            )
            # Pumpkin on right tread
            pumpkin = s3d.at(
                s3d.material(s3d.sphere(f"pumpkin_{i}", 160), *PUMPKIN),
                x=220,
                y=-190 + i * 20,
                z=tz + 28,
            )
            parts.extend([pot, mum, pumpkin])

    return s3d.assembly("sd_orchard_ladder_tiered_pumpkin_steps", *parts)
