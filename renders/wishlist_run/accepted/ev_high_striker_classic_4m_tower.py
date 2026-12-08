"""Classic 4m high striker with anvil base, numbered scale, puck, and brass bell."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
RUBBER = ("rubber", "#222428")
RED = ("painted_metal", "#E03828")
BRASS = ("brass", "#D8AE42")
STEEL = ("steel", "#3A4048")

WIDTH = 1100
DEPTH = 1450
HEIGHT = 4050


def build():
    parts = []
    # Heavy oak anvil base seated at z=0
    base = s3d.at(s3d.material(s3d.box("oak_anvil_base", 1100, 1450, 220), *OAK), z=0)
    parts.append(base)
    # Rubber strike pad on top of base
    pad = s3d.at(s3d.material(s3d.box("rubber_strike_pad", 420, 360, 40), *RUBBER), y=-420, z=220)
    parts.append(pad)

    # 4000 mm tall red painted_metal scale column (z=220..4050)
    with s3d.facets(12):
        col = s3d.at(s3d.material(s3d.cylinder("scale_column", 140, 3830), *RED), z=220)
        puck = s3d.at(s3d.material(s3d.cylinder("sliding_puck", 220, 120), *STEEL), z=1850)
        bell = s3d.at(s3d.material(s3d.dome("brass_bell", 340, 220), *BRASS), z=3830)
        parts.extend([col, puck, bell])

    # Numbered scale rungs on front of column
    for i in range(10):
        rung = s3d.at(
            s3d.material(s3d.box(f"scale_rung_{i}", 180, 24, 24), *BRASS),
            y=-82,
            z=420 + i * 340,
        )
        parts.append(rung)

    return s3d.assembly("ev_high_striker_classic_4m_tower", *parts)
