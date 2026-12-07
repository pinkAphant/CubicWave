"""Floating walnut wall-mount 800mm vanity, two sliding drawers, basin 800x480x620mm, wall +Y."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3A21")
CERAMIC = ("ceramic", "#F5F6F7")
STEEL = ("steel", "#2B2F34")


def build():
    carcass = s3d.at(s3d.material(s3d.box(
        "vanity_carcass", 800, 452, 500), *WALNUT), y=14, z=0)
    cav_top = s3d.at(s3d.box("cav_top", 750, 400, 214), y=-12, z=278)
    notch = s3d.at(s3d.box("drain_notch", 120, 452, 110), y=14, z=392)
    cav_bot = s3d.at(s3d.box("cav_bot", 750, 400, 214), y=-12, z=6)
    s3d.cut(carcass, cav_top, notch, cav_bot)

    drawer_top = s3d.group(
        "drawer_top_leaf",
        s3d.material(s3d.at(s3d.box("drawer_top_front", 760, 20, 210),
                            y=-198, z=280), *WALNUT),
        s3d.material(s3d.chamfer(s3d.at(s3d.box(
            "drawer_top_groove", 300, 8, 16), y=-209, z=370), 4), *WALNUT),
        s3d.material(s3d.at(s3d.box("drawer_top_bottom", 740, 370, 14),
                            y=-15, z=266), *WALNUT))
    drawer_bottom = s3d.group(
        "drawer_bottom_leaf",
        s3d.material(s3d.at(s3d.box("drawer_bottom_front", 760, 20, 210),
                            y=-198, z=16), *WALNUT),
        s3d.material(s3d.chamfer(s3d.at(s3d.box(
            "drawer_bottom_groove", 300, 8, 16), y=-209, z=106), 4), *WALNUT),
        s3d.material(s3d.at(s3d.box("drawer_bottom_bottom", 740, 370, 14),
                            y=-15, z=8), *WALNUT))
    s3d.joint("drawer_top", drawer_top, on=s3d.bbox(carcass, "-Y+Z"),
              kind="prismatic", axis="-Y", range=(0, 300))
    s3d.joint("drawer_bottom", drawer_bottom, on=s3d.bbox(carcass, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 300))

    top = s3d.at(s3d.material(s3d.box(
        "ceramic_top", 800, 480, 45), *CERAMIC), z=500)
    bowl = s3d.at(s3d.box("bowl_cutter", 480, 330, 30), y=-30, z=515)
    drain_hole = s3d.at(s3d.cylinder("drain_cutter", 56, 40), y=-30, z=505)
    s3d.cut(top, bowl, drain_hole)

    faucet_base = s3d.at(s3d.material(s3d.cylinder(
        "faucet_base", 56, 30), *STEEL), y=150, z=535)
    faucet_riser = s3d.material(s3d.wire(
        "faucet_riser", [(0, 150, 558), (0, 150, 608)], 24), *STEEL)
    faucet_spout = s3d.material(s3d.wire(
        "faucet_spout", [(0, 150, 610), (0, 60, 598)], 20), *STEEL)
    return s3d.assembly("vanity_bath_floating_800", carcass, drawer_top,
                        drawer_bottom, top, faucet_base, faucet_riser,
                        faucet_spout)
