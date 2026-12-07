"""mon_fountain_park_bubbler — 480x520x1020 mm dual-height municipal park drinking bubbler.

Fluted dark-green pedestal on a concrete base plate with a recessed brushed-steel
top bowl, chrome bubbler nozzle and push-button, plus a cantilevered side dog bowl
with a shallow water disc.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#84847d")
GREEN = ("painted_metal", "#2c4a34")
STEEL = ("brushed_steel", "#a8b0b8")
CHROME = ("chrome", "#cfd6dc")
WATER = ("water", "#3f7f9a")


def build():
    base = s3d.material(s3d.at(s3d.box("base_plate", 480, 420, 60), z=0), *CONCRETE)

    with s3d.facets(8):
        pedestal = s3d.material(
            s3d.at(s3d.cylinder("bubbler_pedestal", 260, 860), z=60), *GREEN)

    # recessed brushed-steel top bowl z=920..1020
    with s3d.facets(12):
        bowl = s3d.cylinder("top_bowl", 340, 100)
        bowl = s3d.cut(bowl, s3d.at(s3d.cylinder("top_bowl_cavity", 280, 70), z=50))
    bowl = s3d.material(s3d.at(bowl, z=920), *STEEL)

    # chrome curved bubbler nozzle + push-button boss
    with s3d.facets(8):
        nozzle = s3d.wire("bubbler_nozzle",
                          [(0, 150, 975), (0, 120, 1005), (0, 70, 995)], 26)
        button = s3d.cylinder("push_button", 54, 36)
    nozzle = s3d.material(nozzle, *CHROME)
    button = s3d.at(button, x=150, z=955, ry=90)
    button = s3d.material(button, *CHROME)

    # cantilevered side dog-bowl basin projecting +Y at z=160
    arm = s3d.material(s3d.at(s3d.box("dog_bowl_arm", 140, 160, 70), y=160, z=170), *GREEN)
    dog_bowl = None
    with s3d.facets(12):
        dog_bowl = s3d.cylinder("dog_bowl", 240, 90)
        dog_bowl = s3d.cut(dog_bowl, s3d.at(s3d.cylinder("dog_bowl_cavity", 190, 60), z=40))
    dog_bowl = s3d.material(s3d.at(dog_bowl, y=190, z=160), *STEEL)
    with s3d.facets(8):
        water = s3d.material(s3d.at(s3d.cylinder("dog_bowl_water", 180, 16), y=190, z=200), *WATER)

    return s3d.assembly(
        "mon_fountain_park_bubbler",
        base, pedestal, bowl, nozzle, button, arm, dog_bowl, water,
    )
