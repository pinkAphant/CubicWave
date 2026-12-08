"""Stepped Aztec sun-disc parade float with towering brass medallion."""
import sand3d as s3d

CONCRETE = ("concrete", "#C8B078")
BRASS = ("brass", "#E2B644")
TURQUOISE = ("painted_metal", "#2A9D8F")
CRIMSON = ("painted_metal", "#B81D24")


def build():
    parts = []
    # Stepped concrete pyramid base (2800 x 1250 x 1100)
    parts.append(s3d.at(s3d.material(s3d.box("float_base_1", 2800, 1250, 380), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("float_base_2", 2300, 1050, 380), *CONCRETE), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("float_base_3", 1800, 850, 340), *CONCRETE), z=760))

    # Central turquoise pedestal column
    parts.append(s3d.at(s3d.material(s3d.box("sun_pedestal", 420, 420, 480), *TURQUOISE), z=1100))

    # Towering brass carved sun medallion (d=1200, z=1450..2650)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sun_disc", 1200, 160), *BRASS), y=80, z=2050, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sun_inner_ring", 760, 200), *CRIMSON), y=100, z=2050, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sun_center", 340, 240), *BRASS), y=120, z=2050, rx=90))

    # 8 radiating brass sun rays reaching z=2650
    for i in range(8):
        import math
        ang = i * (2 * math.pi / 8)
        rx_pos = int(round(760 * math.cos(ang)))
        rz_pos = int(round(2050 + 760 * math.sin(ang)))
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"sun_ray_{i}", 140, 120, 220), *BRASS),
                x=rx_pos,
                y=0,
                z=rz_pos - 110,
                ry=-int(round((ang * 180 / math.pi) - 90)),
            )
        )

    return s3d.assembly("wf_carnival_float_aztec_sun", *parts)
