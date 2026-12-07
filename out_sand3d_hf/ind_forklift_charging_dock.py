"""Warehouse electric-forklift battery charging dock station with protective bollards."""
import sand3d as s3d

DARK_STEEL = ("steel", "#363C44")
YELLOW = ("painted_metal", "#E8B820")
AMBER = ("light", "#FFAA2B")
BLACK = ("rubber", "#1E2024")
GREY = ("plastic", "#7A828A")


def build():
    # Shared steel floor baseplate (1480 x 760 x 24 mm at z=0)
    baseplate = s3d.at(s3d.material(s3d.box("dock_baseplate", 1480, 760, 24), *DARK_STEEL), z=0)

    # Central charger cabinet (840 x 520 x 1316 mm at z=24..1340)
    cab_back = s3d.at(s3d.material(s3d.box("charger_back", 840, 24, 1316), *DARK_STEEL), y=248, z=24)
    cab_l = s3d.at(s3d.material(s3d.box("charger_wall_l", 24, 496, 1316), *DARK_STEEL), x=-408, y=-12, z=24)
    cab_r = s3d.at(s3d.material(s3d.box("charger_wall_r", 24, 496, 1316), *DARK_STEEL), x=408, y=-12, z=24)
    cab_top = s3d.at(s3d.material(s3d.box("charger_top", 792, 496, 460), *DARK_STEEL), y=-12, z=880)
    cab_floor = s3d.at(s3d.material(s3d.box("charger_floor", 792, 496, 24), *DARK_STEEL), y=-12, z=24)

    # Front ammeter + glowing amber light
    ammeter = s3d.at(s3d.material(s3d.box("analog_ammeter", 160, 18, 120), *GREY), x=-160, y=-262, z=1040)
    amber_light = s3d.at(s3d.material(s3d.box("amber_charging_light", 48, 18, 48), *AMBER), x=140, y=-262, z=1080)

    parts = [baseplate, cab_back, cab_l, cab_r, cab_top, cab_floor, ammeter, amber_light]

    # Twin protective safety-yellow floor bollards (d=140, h=1020 mm)
    with s3d.facets(12):
        for side, bx in [("left", -640), ("right", 640)]:
            parts.append(
                s3d.at(s3d.material(s3d.cylinder(f"safety_bollard_{side}", 140, 1000), *YELLOW), x=bx, y=-140, z=24)
            )

    # Side coiled rubber charging cable + Anderson plug on hook
    with s3d.facets(8):
        hook = s3d.at(s3d.material(s3d.box("cable_hook", 36, 48, 24), *DARK_STEEL), x=438, y=0, z=960)
        coil = s3d.at(s3d.material(s3d.torus("rubber_cable_coil", 220, 32), *BLACK), x=446, y=0, z=840, ry=90)
        plug = s3d.at(s3d.material(s3d.box("anderson_plug", 36, 72, 64), *GREY), x=446, y=-90, z=720)
        parts.extend([hook, coil, plug])

    # Hinged lower transformer access door
    door_panel = s3d.at(s3d.material(s3d.box("transformer_door", 784, 20, 820), *DARK_STEEL), y=-248, z=52)
    door_latch = s3d.at(s3d.material(s3d.box("transformer_latch", 24, 14, 72), *YELLOW), x=330, y=-260, z=520)
    door_group = s3d.group("charger_door_group", door_panel, door_latch)
    s3d.joint("charger_service_door", door_group, on=s3d.bbox(cab_l, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("ind_forklift_charging_dock", *parts, door_group)
