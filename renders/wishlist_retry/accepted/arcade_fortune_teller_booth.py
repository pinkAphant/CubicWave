"""Vintage Zoltar-style fortune-teller automaton cabinet with glass showcase and crystal orb."""
import sand3d as s3d

OAK = ("oak", "#6E462A")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C9A24B")
MARQUEE = ("brass", "#E8B422")
ORB = ("light", "#AA66FF")


def build():
    parts = []
    # Carved oak lower base (780 x 740 x 960)
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_base", 780, 740, 960), *OAK), x=0, y=0, z=0))
    # Three-sided glass upper showcase (z=960..1720)
    parts.append(s3d.at(s3d.material(s3d.box("showcase_back", 740, 24, 760), *GLASS), x=0, y=350, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_left", 24, 700, 760), *GLASS), x=-370, y=0, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_right", 24, 700, 760), *GLASS), x=370, y=0, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("showcase_top", 780, 740, 40), *OAK), x=0, y=0, z=1720))

    # Brass bust & glowing crystal orb inside showcase
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bust_pedestal", 220, 260), *BRASS), x=0, y=40, z=960))
        parts.append(s3d.at(s3d.material(s3d.sphere("bust_head", 200), *BRASS), x=0, y=40, z=1220))
        parts.append(s3d.at(s3d.material(s3d.sphere("crystal_orb", 180), *ORB), x=0, y=-160, z=1020))

    # Arched brass marquee crown (z=1760..1980)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_arch", 780, 120, 220), *MARQUEE), x=0, y=-300, z=1760))
    return s3d.assembly("arcade_fortune_teller_booth", *parts)
