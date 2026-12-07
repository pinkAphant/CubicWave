"""Compact corner-store express checkout counter (1400x750x920mm)."""
import sand3d as s3d

CREAM = ("painted_metal", "#E6DFCF")
RUBBER = ("rubber", "#1D1F22")
BIRCH = ("birch", "#D8B888")
BUMPER = ("plastic", "#D94E3B")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    kick = s3d.at(s3d.material(s3d.box("rubber_kick_strip", 1360, 690, 80), *RUBBER), x=0, y=0, z=0)

    # Carcass hollowed on clerk side (+Y) and impulse niche on customer side (-Y)
    carc_raw = s3d.box("checkout_carcass_raw", 1400, 716, 780)
    clerk_cut = s3d.at(s3d.box("clerk_cavity_cut", 1260, 460, 690), x=0, y=150, z=45)
    niche_cut = s3d.at(s3d.box("impulse_niche_cut", 1100, 180, 260), x=0, y=-300, z=440)
    carcass = s3d.at(s3d.material(s3d.cut(carc_raw, clerk_cut, niche_cut), *CREAM), x=0, y=0, z=80)

    countertop = s3d.at(s3d.material(s3d.chamfer(s3d.box("birch_countertop", 1400, 742, 60), 4), *BIRCH), x=0, y=0, z=860)
    bumper = s3d.at(s3d.material(s3d.box("front_bumper_rail", 1380, 20, 36), *BUMPER), x=0, y=-364, z=360)

    # Twin hinged clerk-side cabinet doors (+Y)
    door_l = s3d.at(s3d.material(s3d.box("under_door_l_panel", 622, 22, 684), *CREAM), x=-314, y=352, z=126)
    handle_l = s3d.at(s3d.material(s3d.box("under_door_l_handle", 16, 18, 90), *STEEL), x=-40, y=364, z=560)
    door_l_grp = s3d.group("under_door_l_group", door_l, handle_l)
    s3d.joint("under_door_l", door_l_grp, on=s3d.bbox(carcass, "-X+Y-Z"), kind="revolute", axis="Z", range=(0, 100))

    door_r = s3d.at(s3d.material(s3d.box("under_door_r_panel", 622, 22, 684), *CREAM), x=314, y=352, z=126)
    handle_r = s3d.at(s3d.material(s3d.box("under_door_r_handle", 16, 18, 90), *STEEL), x=40, y=364, z=560)
    door_r_grp = s3d.group("under_door_r_group", door_r, handle_r)
    s3d.joint("under_door_r", door_r_grp, on=s3d.bbox(carcass, "+X+Y-Z"), kind="revolute", axis="-Z", range=(0, 100))

    return s3d.assembly(
        "bodega_checkout_express_lane",
        kick,
        carcass,
        countertop,
        bumper,
        door_l_grp,
        door_r_grp,
    )
