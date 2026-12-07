"""C12 3000x3000x760 mm urban plaza concrete skate-planter ledge seated at z=0: 200 mm plaza slab topped by a centered 1600x2200 thick-rimmed concrete planter box with waxed brushed-steel grind strips capping the rim (top z=760), filled with recessed dark soil and low faceted grass tufts."""
import sand3d as s3d

W, D = 3000, 3000
BASE_H = 200
RIM_TOP = 720
PLANT_TOP = 760
PW, PD = 1600, 2200
WALL = 100
CONC = ("concrete", "#d4d0c5")
BOXC = ("concrete", "#c3bfb4")
IRON = ("brushed_steel", "#b5bcc4")
SOIL = ("soil", "#564334")
GRASS = ("grass", "#4d783a")


def build():
    slab = s3d.material(s3d.box("planter_plaza_slab", W, D, BASE_H), *CONC)
    box = s3d.material(s3d.box("planter_box", PW, PD, RIM_TOP - BASE_H), *BOXC)
    cavity = s3d.at(s3d.box("planter_cavity", PW - 2 * WALL, PD - 2 * WALL, RIM_TOP - BASE_H),
                    z=BASE_H + 120)
    box = s3d.cut(box, cavity)
    box = s3d.at(box, z=BASE_H)
    soil = s3d.material(s3d.box("planter_soil", PW - 2 * WALL - 8, PD - 2 * WALL - 8, 80), *SOIL)
    soil = s3d.at(soil, z=BASE_H + 120)
    parts = [slab, box, soil]
    # waxed steel grind strips capping the rim (proud, top z=760)
    for nm, w, d, x, y in (
        ("front", PW - 12, 60, 0, -(PD / 2 - 36)),
        ("back", PW - 12, 60, 0, PD / 2 - 36),
        ("left", 60, PD - 132, -(PW / 2 - 36), 0),
        ("right", 60, PD - 132, PW / 2 - 36, 0),
    ):
        strip = s3d.material(s3d.box("planter_iron_%s" % nm, w, d, PLANT_TOP - RIM_TOP), *IRON)
        strip = s3d.at(strip, x=x, y=y, z=RIM_TOP)
        parts.append(strip)
    # low faceted grass tufts rooted in the soil
    with s3d.facets(8):
        for i, (gx, gy) in enumerate(((-350, -700), (250, -250), (-150, 300), (380, 750), (-420, 800))):
            tuft = s3d.material(s3d.cone("grass_tuft_%d" % i, 180, 140, d2=40), *GRASS)
            tuft = s3d.at(tuft, x=gx, y=gy, z=BASE_H + 200)
            parts.append(tuft)
    return s3d.assembly("c12_skate_ledge_planter_3x3", *parts)
