"""900mm farmhouse apron-front ceramic kitchen sink cabinet with gooseneck faucet."""
import sand3d as s3d

BIRCH = ("birch", "#EAE4D8")
CERAMIC = ("ceramic", "#F5F6F7")
MARBLE = ("marble", "#DFDCD4")
BRASS = ("brass", "#CCA03D")

W, D, H = 900, 600, 1140


def build():
    parts = []
    # 100 mm toe kick + lower under-sink storage carcass (open front -Y, z=100..660)
    toe_kick = s3d.at(s3d.material(s3d.box("cabinet_toe_kick", 880, 520, 100), *BIRCH), x=0, y=30, z=0)
    bot_deck = s3d.at(s3d.material(s3d.box("cabinet_bottom_deck", 900, 600, 24), *BIRCH), x=0, y=0, z=100)
    back_wall = s3d.at(s3d.material(s3d.box("cabinet_back_wall", 892, 24, 744), *BIRCH), x=0, y=288, z=124)
    side_l = s3d.at(s3d.material(s3d.box("cabinet_side_left", 24, 572, 744), *BIRCH), x=-438, y=-10, z=124)
    side_r = s3d.at(s3d.material(s3d.box("cabinet_side_right", 24, 572, 744), *BIRCH), x=438, y=-10, z=124)
    mid_rail = s3d.at(s3d.material(s3d.box("sink_support_rail", 852, 560, 24), *BIRCH), x=0, y=-10, z=636)
    parts.extend([toe_kick, bot_deck, back_wall, side_l, side_r, mid_rail])

    # Exposed white ceramic farmhouse apron basin (820x540x234 at z=660..894, hollowed 740x440x204 bowl)
    basin_raw = s3d.at(s3d.material(s3d.box("farmhouse_ceramic_basin", 820, 540, 234), *CERAMIC), x=0, y=-30, z=660)
    basin_cav = s3d.at(s3d.box("sink_bowl_cavity", 740, 440, 220), x=0, y=-30, z=690)
    basin = s3d.cut(basin_raw, basin_cav)
    parts.append(basin)

    # Rear marble faucet deck + side counter strips (z=876..900)
    faucet_deck = s3d.at(s3d.material(s3d.box("marble_faucet_deck", 852, 80, 32), *MARBLE), x=0, y=250, z=868)
    counter_l = s3d.at(s3d.material(s3d.box("marble_strip_left", 40, 600, 32), *MARBLE), x=-430, y=0, z=868)
    counter_r = s3d.at(s3d.material(s3d.box("marble_strip_right", 40, 600, 32), *MARBLE), x=430, y=0, z=868)
    parts.extend([faucet_deck, counter_l, counter_r])

    # Tall brass bridge-style faucet + twin cross handles (to z=1140)
    with s3d.facets(8):
        for side, fx in (("left", -80), ("right", 80)):
            riser = s3d.at(s3d.material(s3d.cylinder(f"faucet_riser_{side}", 24, 96), *BRASS), x=fx, y=250, z=898)
            handle = s3d.at(s3d.material(s3d.box(f"cross_handle_{side}", 44, 24, 16), *BRASS), x=fx, y=232, z=940)
            parts.extend([riser, handle])
        bridge = s3d.at(s3d.material(s3d.cylinder("faucet_bridge_bar", 22, 180), *BRASS), x=-90, y=250, z=978, ry=90)
        spout_v = s3d.at(s3d.material(s3d.cylinder("faucet_gooseneck_v", 22, 162), *BRASS), x=0, y=250, z=978)
        spout_h = s3d.at(s3d.material(s3d.cylinder("faucet_gooseneck_h", 22, 120), *BRASS), x=0, y=250, z=1128, rx=90)
        parts.extend([bridge, spout_v, spout_h])

    # Twin shaker doors via `door_l` and `door_r`
    for side, dx, jname, axis in (("left", -212, "door_l", "-Z"), ("right", 212, "door_r", "Z")):
        panel = s3d.at(s3d.material(s3d.box(f"shaker_door_panel_{side}", 420, 22, 508), *BIRCH), x=dx, y=-274, z=126)
        knob = s3d.at(s3d.material(s3d.box(f"door_brass_knob_{side}", 20, 20, 20), *BRASS), x=dx + (160 if side == "left" else -160), y=-290, z=560)
        door_grp = s3d.group(f"shaker_door_{side}", panel, knob)
        anchor = side_l if side == "left" else side_r
        hinge = s3d.joint(jname, door_grp, on=s3d.bbox(anchor, "-Y"), kind="revolute", axis=axis, range=(0, 105))
        parts.append(hinge)

    return s3d.assembly("kitchen_sink_farmhouse_cabinet", *parts)
