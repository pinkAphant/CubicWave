"""mt_smash_porta_potty - 1200 x 1200 x 2300 mm blue plastic porta-potty booth.

Three islands so it can fly apart: body (z 0..2100, door pocket cut in the -Y face), door (10 mm
clear of the pocket on every side), roof cap (10 mm above the body) with a vent stack.
"""
import sand3d as s3d

BLUE = ("plastic", "#2457c5")
DOOR = ("plastic", "#4f86e8")
WHITE = ("plastic", "#f2f2f2")
GREY = ("steel", "#9aa0a6")


def build():
    body = s3d.at(s3d.box("body", 1200, 1200, 2100), z=0)
    pocket = s3d.at(s3d.box("door_pocket", 800, 60, 1900), y=-570, z=100)  # y -600..-540
    body = s3d.cut(body, pocket)
    s3d.material(body, *BLUE)

    door = s3d.at(s3d.box("door", 780, 20, 1880), y=-580, z=110)  # y -590..-570
    s3d.material(door, *DOOR)
    handle = s3d.at(s3d.box("door_handle", 40, 30, 160), x=250, y=-585, z=1000)  # embeds in door
    s3d.material(handle, *GREY)
    door = s3d.group("door_assembly", door, handle)

    roof = s3d.at(s3d.box("roof_cap", 1200, 1200, 90), z=2110)  # 2110..2200
    s3d.material(roof, *WHITE)
    stack = s3d.at(s3d.cylinder("vent_stack", 160, 110), x=-300, y=300, z=2190)  # 2190..2300
    s3d.material(stack, *WHITE)
    cap = s3d.group("roof_assembly", roof, stack)
    return s3d.assembly("mt_smash_porta_potty", body, door, cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/mt_smash_porta_potty.glb")
