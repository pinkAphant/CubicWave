"""plant_aloe_vera_ceramic — spiky aloe vera in speckled white ceramic planter.

280x280x360mm, base z=0. 12-facet tapered ceramic pot (h=150mm,
s3d.facets(12), ceramic #EDEAE3) with soil bed; 12 chunky triangular-section
tapered aloe spears (28..50mm thick at base, heights 150..249mm radiating
outward at 8..32 deg from center, leaf #528C5C) built as 3-facet cones.
"""
import sand3d as s3d

W, D, H = 280, 280, 360
CERAMIC = ("ceramic", "#EDEAE3")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#528C5C")

POT_H = 150

# (height_mm, tilt_deg, azimuth_deg) per spear
SPEARS = [(150 + 9 * i, 14 + 1.2 * i, 40 + 35 * i) for i in range(9)]
SPEARS += [(233, 8.5, 200), (240, 47.6, 0), (249, 46, 90)]


def build():
    pot_profile = s3d.poly([(85, 0), (99, POT_H), (73, POT_H), (65, 12)])
    with s3d.facets(12):
        pot = s3d.material(s3d.revolve("ceramic_pot", pot_profile), *CERAMIC)
    soil = s3d.material(
        s3d.at(s3d.cylinder("soil_bed", 200, 14), z=POT_H - 16), *SOIL
    )

    leaves = []
    for i, (tall, tilt, ang) in enumerate(SPEARS):
        with s3d.facets(3):
            spear = s3d.cone("aloe_spear_%02d" % i, (14 + min(i, 11)) * 2,
                             round(tall), d2=4)
        spear = s3d.at(spear, z=POT_H - 20, rx=-tilt, rz=ang)
        leaves.append(s3d.material(spear, *LEAF))

    return s3d.assembly("plant_aloe_vera_ceramic", pot, soil, *leaves)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_aloe_vera_ceramic.glb")
