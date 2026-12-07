"""Contoured Strat-style electric guitar resting on an A-frame steel stand (340x280x1020 mm)."""
import sand3d as s3d

STAND_STEEL = ("steel", "#34383E")
RUBBER = ("rubber", "#22252A")
BODY_RED = ("painted_metal", "#D42626")
PICKGUARD = ("plastic", "#F4F4F0")
NECK_OAK = ("oak", "#D4A86A")
FRET_DARK = ("walnut", "#3E2818")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # A-frame steel stand seated at z=0 (340x280x420 mm)
    for sx in (-150, 150):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_foot_{sx}", 24, 280, 22), *RUBBER), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_f_{sx}", 20, 20, 410), *STAND_STEEL), x=sx, y=-105, z=22, rx=-14))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_b_{sx}", 16, 20, 410), *STAND_STEEL), x=sx, y=105, z=22, rx=14))
    parts.append(s3d.at(s3d.material(s3d.box("stand_top_hinge", 324, 36, 26), *STAND_STEEL), z=405))
    # Cushioned lower cradle arms
    for sx in (-105, 105):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_arm_{sx}", 24, 110, 24), *RUBBER), x=sx, y=-85, z=125))

    # Contoured Strat-style double-cutaway body resting on cradle at z=145..575
    lower_bout = s3d.at(s3d.chamfer(s3d.material(s3d.box("guitar_lower_bout", 340, 44, 240), *BODY_RED), 14), y=-42, z=145)
    upper_waist = s3d.at(s3d.chamfer(s3d.material(s3d.box("guitar_waist", 240, 48, 150), *BODY_RED), 12), y=-42, z=360)
    horn_l = s3d.at(s3d.chamfer(s3d.material(s3d.box("guitar_horn_l", 68, 40, 125), *BODY_RED), 10), x=-112, y=-42, z=440)
    horn_r = s3d.at(s3d.chamfer(s3d.material(s3d.box("guitar_horn_r", 64, 40, 95), *BODY_RED), 10), x=108, y=-42, z=430)
    parts.extend([lower_bout, upper_waist, horn_l, horn_r])

    # White pickguard + 3 slanted single-coil pickups + chrome bridge
    parts.append(s3d.at(s3d.material(s3d.box("pickguard_plate", 215, 10, 235), *PICKGUARD), x=-12, y=-66, z=235))
    for idx, pz in enumerate((265, 325, 385), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"pickup_{idx}", 72, 12, 20), *PICKGUARD), x=0, y=-72, z=pz, ry=8 if idx == 1 else 0))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_bridge", 86, 16, 44), *CHROME), y=-68, z=195))

    # Oak neck + dark walnut fretboard + headstock + 6 chrome tuning pegs
    parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 54, 22, 415), *NECK_OAK), y=-38, z=465))
    parts.append(s3d.at(s3d.material(s3d.box("fretboard", 52, 10, 415), *FRET_DARK), y=-50, z=465))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("headstock", 74, 20, 145), *NECK_OAK), 8), x=10, y=-38, z=875))
    with s3d.facets(8):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tuner_peg_{i}", 14, 24), *CHROME), x=-38, y=-38, z=895 + i * 21, ry=90))

    return s3d.assembly("hobby_electric_guitar_strat_stand", *parts)
