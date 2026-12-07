"""Side-by-side civic blue/green dual recycling kiosk bin (1120x560x1060 mm).

Hollowed rectangular steel cabinet on z=0 with a real hinged front emptying service
door (joint service_door_hinge, revolute axis Z, range 0..105 deg) and two
color-coded sloped hoods: blue left with circular bottle drop (d=160), green right
with a wide paper slot (340x70).
"""
import sand3d as s3d

W, D, H = 1120, 560, 1060
CAB_H = 820

STEEL = ("steel", "#5A6066")
BLUE = ("painted_metal", "#2B5FC0")
GREEN = ("painted_metal", "#2E7D46")
BRUSHED = ("brushed_steel", "#9AA0A6")


def _hood(name, mat, hole_slot):
    hood = s3d.box(name, 540, 540, 160)
    hood = s3d.join(hood, s3d.at(s3d.wedge(name + "_slope", 540, 540, 80, top=260), z=160))
    if hole_slot == "circle":
        hood = s3d.hole(hood, 160, on=(0, 0), depth=260)
    else:
        hood = s3d.cut(hood, s3d.at(s3d.extrude(name + "_slot", s3d.slot(340, 70), 260), z=0))
    return s3d.material(hood, *mat)


def build():
    cabinet = s3d.box("cabinet", W, D, CAB_H)
    cabinet = s3d.cut(cabinet, s3d.at(s3d.box("cab_void", 1040, 480, 740), z=60))
    cabinet = s3d.cut(cabinet, s3d.at(s3d.box("door_aperture", 1016, 60, 716), y=-260, z=52))
    cabinet = s3d.at(s3d.material(cabinet, *STEEL), z=0)

    divider = s3d.at(s3d.material(s3d.box("bin_divider", 20, 470, 700), *STEEL), z=60)

    door = s3d.chamfer(s3d.box("service_door", 1000, 20, 700), 6)
    handle = s3d.at(s3d.box("door_pull", 160, 12, 36), z=560, y=-8)
    door_leaf = s3d.group("service_door_leaf",
                          s3d.material(door, *BRUSHED),
                          s3d.material(handle, *STEEL))
    door_leaf = s3d.at(door_leaf, y=-264, z=60)
    door_leaf = s3d.joint("service_door_hinge", door_leaf,
                          on=s3d.bbox(cabinet, "-X-Y"),
                          kind="revolute", axis="Z", range=(0, 105))

    blue_hood = s3d.at(_hood("blue_hood", BLUE, "circle"), x=-280, z=CAB_H)
    green_hood = s3d.at(_hood("green_hood", GREEN, "slot"), x=280, z=CAB_H)

    return s3d.assembly("trash_bin_recycling_dual",
                        cabinet, divider, door_leaf, blue_hood, green_hood)
