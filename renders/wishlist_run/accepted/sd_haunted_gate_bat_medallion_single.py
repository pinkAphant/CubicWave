"""Single Gothic garden gate with faceted bat-wing medallion."""
import sand3d as s3d

ROCK_MAT = ('rock', '#4A4E52')
STEEL_MAT = ('steel', '#23262B')
MOSS_MAT = ('moss', '#4C6B3C')

WIDTH = 1350
DEPTH = 160
HEIGHT = 1950


def build():
    parts = []
    # Two 180x180x1950 mm rock piers at x=+-585 (spanning 1350 mm total width)
    for side, px in [('left', -585), ('right', 585)]:
        pier = s3d.at(s3d.material(s3d.box(f'gate_pier_{side}', 180, DEPTH, HEIGHT), *ROCK_MAT), x=px, z=0)
        cap = s3d.at(s3d.material(s3d.box(f'pier_cap_{side}', 180, DEPTH, 60), *MOSS_MAT), x=px, z=1890)
        parts.extend([pier, cap])

    # Steel vertical-bar gate leaf (1000 mm wide, hinged on left pier)
    leaf_parts = []
    for bx in [-460, -230, 0, 230, 460]:
        bar = s3d.at(s3d.material(s3d.box(f'vert_bar_{bx}', 24, 24, 1720), *STEEL_MAT), x=bx, y=0, z=120)
        leaf_parts.append(bar)

    rail_bot = s3d.at(s3d.material(s3d.box('gate_rail_bot', 980, 28, 40), *STEEL_MAT), x=0, y=0, z=120)
    rail_top = s3d.at(s3d.material(s3d.box('gate_rail_top', 980, 28, 40), *STEEL_MAT), x=0, y=0, z=1680)
    leaf_parts.extend([rail_bot, rail_top])

    # Spiked top rail (5 spikes reaching z=1950)
    for sx in [-400, -200, 0, 200, 400]:
        spike = s3d.at(s3d.material(s3d.cone(f'top_spike_{sx}', 24, 230, d2=4), *STEEL_MAT), x=sx, y=0, z=1720)
        leaf_parts.append(spike)

    # Central faceted bat-wing medallion (s3d.facets(8))
    with s3d.facets(8):
        medallion = s3d.at(s3d.material(s3d.cylinder('bat_medallion', 220, 24), *STEEL_MAT), x=0, y=-12, z=900, rx=90)
        leaf_parts.append(medallion)

    leaf_group = s3d.group('gate_leaf_group', *leaf_parts)
    s3d.joint('gate_leaf_hinge', leaf_group, on=s3d.bbox(parts[0], '+X-Z'), kind='revolute', axis='Z', range=(0, 100))
    parts.append(leaf_group)

    return s3d.assembly('sd_haunted_gate_bat_medallion_single', *parts)
