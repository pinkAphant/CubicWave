"""14-inch chrome acoustic snare drum on a tripod concert basket stand."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D6DBE1")
WHITE = ("plastic", "#F3F2EE")
RUBBER = ("rubber", "#23262A")
STEEL = ("steel", "#454A52")


def build():
    parts = []
    with s3d.facets(4):
        post = s3d.at(
            s3d.material(s3d.cylinder("stand_center_tube", 26, 510), *CHROME),
            z=120,
        )
        hub = s3d.at(
            s3d.material(s3d.cylinder("basket_hub", 44, 40), *STEEL),
            z=620,
        )
        parts.extend([post, hub])

        for i, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(256 * math.cos(rad))
            fy = round(256 * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", 30, 18), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            leg = s3d.material(
                s3d.loft(
                    f"tripod_leg_{i}",
                    s3d.at(s3d.circle(16), x=fx, y=fy, z=14),
                    s3d.at(s3d.circle(16), x=0, y=0, z=154 + i * 5),
                ),
                *CHROME,
            )
            basket_arm = s3d.material(
                s3d.loft(
                    f"basket_arm_{i}",
                    s3d.at(s3d.circle(14), x=0, y=0, z=634 + i * 5),
                    s3d.at(
                        s3d.circle(14),
                        x=round(170 * math.cos(rad)),
                        y=round(170 * math.sin(rad)),
                        z=674 + i * 5,
                    ),
                ),
                *CHROME,
            )
            parts.extend([foot, leg, basket_arm])

    with s3d.facets(16):
        shell = s3d.at(
            s3d.material(s3d.cylinder("snare_shell", 360, 144), *CHROME),
            z=664,
        )
        batter_head = s3d.at(
            s3d.material(s3d.cylinder("batter_head", 354, 12), *WHITE),
            z=808,
        )
        top_hoop = s3d.at(
            s3d.material(s3d.cylinder("top_snare_hoop", 374, 14), *CHROME),
            z=800,
        )
        bot_hoop = s3d.at(
            s3d.material(s3d.cylinder("bottom_snare_hoop", 374, 14), *CHROME),
            z=654,
        )
        parts.extend([shell, batter_head, top_hoop, bot_hoop])

    throw_off = s3d.at(
        s3d.material(s3d.box("snare_throw_off", 26, 24, 54), *STEEL),
        x=188,
        y=0,
        z=710,
    )
    parts.append(throw_off)

    return s3d.assembly("inst_drum_snare_stand", *parts)
