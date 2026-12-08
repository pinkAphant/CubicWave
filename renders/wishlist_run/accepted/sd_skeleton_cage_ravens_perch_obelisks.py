"""Miniature gothic birdcage spire with two ravens and a candle stub."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
RAVEN = ("plastic", "#1A1C20")
FLAME = ("light", "#FF9828")
WAX = ("ceramic", "#E8E0CC")

WIDTH = 560
DEPTH = 560
HEIGHT = 1640


def build():
    parts = []
    # Stepped pedestal (560 x 560 x 160)
    step1 = s3d.at(s3d.material(s3d.box("pedestal_step_1", 560, 560, 80), *STEEL), z=0)
    step2 = s3d.at(s3d.material(s3d.box("pedestal_step_2", 440, 440, 80), *STEEL), z=80)
    parts.extend([step1, step2])

    with s3d.facets(8):
        # Lower cage floor & upper cage floor
        floor_low = s3d.at(s3d.material(s3d.cylinder("cage_floor_low", 420, 24), *STEEL), z=160)
        floor_high = s3d.at(s3d.material(s3d.cylinder("cage_floor_high", 420, 24), *STEEL), z=760)
        parts.extend([floor_low, floor_high])

        # 8 vertical cage bars (z=184..760)
        for i in range(8):
            bx = int(round(180 * __import__("math").cos(i * 2 * 3.14159 / 4)))
            by = int(round(180 * __import__("math").sin(i * 2 * 3.14159 / 4)))
            bar = s3d.at(s3d.material(s3d.cylinder(f"cage_bar_{i}", 18, 576), *STEEL), x=bx, y=by, z=184)
            parts.append(bar)

        # Pointed-arch wire cage spire (z=784..1640)
        spire_base = s3d.at(s3d.material(s3d.cylinder("spire_base", 420, 24), *STEEL), z=784)
        spire_mid = s3d.at(s3d.material(s3d.cone("spire_mid", 420, 420, d2=120), *STEEL), z=808)
        spire_tip = s3d.at(s3d.material(s3d.cone("spire_tip", 120, 412, d2=0), *STEEL), z=1228)
        parts.extend([spire_base, spire_mid, spire_tip])

        # Two perched ravens inside the cage
        for idx, rx in enumerate((-90, 90)):
            r_body = s3d.at(s3d.material(s3d.sphere(f"raven_body_{idx}", 110), *RAVEN), x=rx, y=0, z=784)
            r_head = s3d.at(s3d.material(s3d.sphere(f"raven_head_{idx}", 64), *RAVEN), x=rx, y=-20, z=860)
            parts.extend([r_body, r_head])

        # Glowing candle stub on the lower cage floor
        candle = s3d.at(s3d.material(s3d.cylinder("candle_stub", 48, 120), *WAX), x=0, y=0, z=184)
        flame = s3d.at(s3d.material(s3d.cone("candle_flame", 28, 48, d2=0), *FLAME), x=0, y=0, z=304)
        parts.extend([candle, flame])

    return s3d.assembly("sd_skeleton_cage_ravens_perch_obelisks", *parts)
