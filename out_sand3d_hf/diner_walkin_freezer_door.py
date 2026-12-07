"""Commercial walk-in cooler/freezer insulated front wall with door (3000x280x3000 mm).

Embossed steel wall with walk-through aperture cut via s3d.cut(), insulated door
with gasket, kickplate, chrome cam latch, red thermometer, amber vapor lamp and
green safety plunger (freezer_door_hinge).
"""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D6")
CHROME = ("chrome", "#DCE2E8")
RED = ("light", "#FF3B30")
AMBER = ("light", "#FFAE22")
GREEN = ("light", "#3BE876")
RUBBER = ("rubber", "#2A2C30")
ALUM = ("aluminium", "#A8B0B8")


def build():
    parts = []
    wall = s3d.at(s3d.material(s3d.box("freezer_wall", 3000, 280, 3000), *STEEL), z=0)
    wall = s3d.cut(wall, s3d.at(s3d.box("door_aperture", 960, 360, 2080), x=400, z=0))
    for x in range(-1350, 1400, 270):
        if abs(x - 400) > 660:
            wall = s3d.cut(wall, s3d.at(s3d.box("emboss_groove", 24, 24, 2700), x=x, y=-128, z=150))
    parts.append(wall)

    parts.append(s3d.at(s3d.material(s3d.box("strap_hinge_a", 150, 60, 60), *CHROME), x=0, y=-80, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("strap_hinge_b", 150, 60, 60), *CHROME), x=0, y=-80, z=1750))

    slab = s3d.at(s3d.material(s3d.box("freezer_door", 920, 110, 2060), *STEEL), x=400, z=10)
    g_t = s3d.at(s3d.material(s3d.box("door_gasket_t", 900, 130, 30), *RUBBER), x=400, z=25)
    g_b = s3d.at(s3d.material(s3d.box("door_gasket_b", 900, 130, 30), *RUBBER), x=400, z=2036)
    g_l = s3d.at(s3d.material(s3d.box("door_gasket_l", 30, 130, 2060), *RUBBER), x=-70, z=10)
    g_r = s3d.at(s3d.material(s3d.box("door_gasket_r", 30, 130, 2060), *RUBBER), x=870, z=10)
    kick = s3d.at(s3d.material(s3d.box("kickplate", 880, 16, 260), *ALUM), x=400, y=-62, z=140)
    latch = s3d.at(s3d.material(s3d.cylinder("latch_handle_bar", 40, 500), *CHROME), x=800, y=-60, z=1150, rz=90)
    cam = s3d.at(s3d.material(s3d.box("cam_latch", 90, 90, 160), *CHROME), x=700, y=-60, z=1150)
    plunger = s3d.at(s3d.material(s3d.cylinder("push_plunger", 120, 80), *GREEN), x=360, y=70, z=1050, ry=90)
    thermo = s3d.at(s3d.material(s3d.box("thermo_screen", 220, 40, 120), *RED), x=250, y=-75, z=1900)
    lamp = s3d.at(s3d.material(s3d.cylinder("vapor_lamp", 90, 60), *AMBER), x=600, y=-55, z=1750, rx=90)
    s3d.joint("freezer_door_hinge", slab, on=s3d.bbox(wall, "-X-Z"), kind="revolute", axis="-Z", range=(0, 115))
    parts += [slab, g_t, g_b, g_l, g_r, kick, latch, cam, plunger, thermo, lamp]

    return s3d.assembly("diner_walkin_freezer_door", *parts)
