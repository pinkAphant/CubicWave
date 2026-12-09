"""Royal cobalt and leaf-gold spiked metal defensive barricade."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    # Twin A-frame cobalt skids seated at z=0
    for sx in (-1, 1):
        skid = s3d.at(
            s3d.material(s3d.box(f"barricade_skid_{sx}", 90, 1150, 60), *COBALT),
            x=sx * 780,
            z=0,
        )
        strut_f = s3d.at(
            s3d.material(s3d.box(f"barricade_strut_f_{sx}", 70, 70, 920), *COBALT),
            x=sx * 780,
            y=-320,
            z=50,
            rx=-18,
        )
        strut_b = s3d.at(
            s3d.material(s3d.box(f"barricade_strut_b_{sx}", 70, 70, 920), *COBALT),
            x=sx * 780,
            y=320,
            z=50,
            rx=18,
        )
        parts.extend([skid, strut_f, strut_b])

    # Central cobalt shield plate with gold trim and razor crossbars
    shield = s3d.at(
        s3d.material(s3d.box("barricade_shield", 1560, 60, 760), *COBALT),
        y=-40,
        z=120,
    )
    trim_top = s3d.at(
        s3d.material(s3d.box("barricade_gold_trim", 1600, 80, 60), *GOLD),
        y=-40,
        z=880,
    )
    parts.extend([shield, trim_top])

    for bz in (320, 580):
        crossbar = s3d.at(
            s3d.material(s3d.box(f"razor_crossbar_{bz}", 1680, 40, 40), *STEEL),
            y=-90,
            z=bz,
            ry=12,
        )
        parts.append(crossbar)

    # Gold spiked crown finials
    with s3d.facets(8):
        for sx in (-1, 1):
            spike = s3d.at(
                s3d.material(s3d.cone(f"gold_spike_{sx}", 120, 260, d2=16), *GOLD),
                x=sx * 680,
                y=-40,
                z=940,
            )
            parts.append(spike)

    return s3d.assembly("c12_cgold_barricade_metal", *parts)
