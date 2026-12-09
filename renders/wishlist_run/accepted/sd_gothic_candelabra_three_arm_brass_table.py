"""Three-arm tarnished brass table candelabra with crimson candles and flames."""
import sand3d as s3d

BRASS = ("brass", "#9E7832")
CERAMIC = ("ceramic", "#6E1822")
FLAME = ("light", "#FFB038")


def build():
    parts = []
    with s3d.facets(10):
        # Stepped circular brass base (320 x 160 x 24)
        base_1 = s3d.at(s3d.material(s3d.cylinder("candelabra_base_1", 160, 14), *BRASS), z=0)
        base_2 = s3d.at(s3d.material(s3d.cylinder("candelabra_base_2", 110, 10), *BRASS), z=14)
        parts.extend([base_1, base_2])

    # Central stem (z=24..340)
    stem = s3d.at(s3d.material(s3d.cylinder("candelabra_stem", 24, 316), *BRASS), z=24)
    parts.append(stem)

    # Crossbar connecting twin side branches (320 mm wide)
    crossbar = s3d.at(s3d.material(s3d.box("candelabra_crossbar", 320, 16, 16), *BRASS), z=240)
    parts.append(crossbar)

    # Three crimson ceramic taper candles + brass holders + flames
    with s3d.facets(8):
        for name, cx, cz in [
            ("center", 0, 340),
            ("left", -150, 256),
            ("right", 150, 256),
        ]:
            holder = s3d.at(s3d.material(s3d.cylinder(f"candle_holder_{name}", 36, 14), *BRASS), x=cx, z=cz)
            candle = s3d.at(s3d.material(s3d.cylinder(f"candle_{name}", 22, 100), *CERAMIC), x=cx, z=cz + 14)
            flame = s3d.at(s3d.material(s3d.cone(f"flame_{name}", 16, 26), *FLAME), x=cx, z=cz + 114)
            parts.extend([holder, candle, flame])

    return s3d.assembly("sd_gothic_candelabra_three_arm_brass_table", *parts)
