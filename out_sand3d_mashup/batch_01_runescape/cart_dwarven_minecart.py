"""Keldagrim riveted iron rail minecart loaded with gold ore (1560x960x980mm)."""
import sand3d as s3d

WOOD_MAT = ('steel', '#454B54')
IRON_MAT = ('steel', '#2B2E34')
CARGO_MAT = ('brass', '#E0B948')


def build():
    parts = []
    with s3d.facets(16):
        for i, (wx, wy) in enumerate(((-440, -400), (440, -400), (-440, 400), (440, 400))):
            wh = s3d.at(s3d.cylinder("rail_wheel_%d" % i, 280, 56), x=wx, y=wy - 28, z=140, rx=90)
            parts.append(s3d.material(wh, *IRON_MAT))
        for i, ax in enumerate((-440, 440)):
            axle = s3d.at(s3d.cylinder("rail_axle_%d" % i, 44, 880), x=ax, y=-440, z=140, rx=90)
            parts.append(s3d.material(axle, *IRON_MAT))
    tub_raw = s3d.at(s3d.chamfer(s3d.box("minecart_tub", 1420, 880, 680), 22), z=240)
    tub_cut = s3d.at(s3d.box("minecart_cut", 1300, 760, 600), z=320)
    ore = s3d.at(s3d.dome("ore_heap", 780, 220), z=760)
    parts.extend([s3d.material(s3d.cut(tub_raw, tub_cut), *WOOD_MAT), s3d.material(ore, *CARGO_MAT)])
    return s3d.assembly("cart_dwarven_minecart", *parts)
