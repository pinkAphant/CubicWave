"""Retro plum-and-cream capsule gachapon vending machine with a clear globe and revolute rotary crank."""
import sand3d as s3d

PLUM = ("painted_metal", "#5C224E")
CREAM = ("glossy_plastic", "#EFE4D4")
CHROME = ("chrome", "#D7DCE4")
GLASS = ("glass", "#DCF0F6")
CAP_A = ("glossy_plastic", "#A63A79")
CAP_B = ("glossy_plastic", "#E8B84B")

STAND_W = 360
STAND_D = 360
STAND_H = 520
CAB_H = 420


def build():
    parts = []
    # Pedestal stand base & column
    foot = s3d.at(s3d.material(s3d.box("gacha_foot_plate", STAND_W, STAND_D, 28), *CHROME), z=0)
    with s3d.facets(10):
        ped_col = s3d.at(s3d.material(s3d.cylinder("gacha_pedestal_col", 120, STAND_H - 28), *PLUM), z=28)
    parts.extend([foot, ped_col])

    # Main machine lower cabinet with carved prize dispenser chute
    cab_raw = s3d.box("gacha_cabinet", 340, 340, CAB_H)
    chute_cut = s3d.at(s3d.box("prize_chute_cut", 140, 120, 120), x=0, y=-120, z=44)
    cabinet = s3d.at(s3d.material(s3d.cut(cab_raw, chute_cut), *PLUM), z=STAND_H)
    parts.append(cabinet)

    # Front chrome coin plate + articulated revolute crank lever
    with s3d.facets(10):
        coin_plate = s3d.at(s3d.material(s3d.box("coin_plate", 180, 16, 150), *CHROME), x=0, y=-178, z=STAND_H + 210)
        parts.append(coin_plate)

        crank_hub = s3d.at(s3d.material(s3d.cylinder("crank_hub", 56, 22), *CHROME), x=0, y=-197, z=STAND_H + 258, rx=90)
        crank_bar = s3d.at(s3d.material(s3d.box("crank_bar", 84, 18, 22), *CREAM), x=0, y=-214, z=STAND_H + 275)
        crank_grp = s3d.group("gacha_crank", crank_hub, crank_bar)
        parts.append(s3d.joint("crank_turn", crank_grp, on=s3d.bbox(coin_plate, "-Y"), kind="revolute", axis="Y", range=(-180, 180)))

    # Clear glass upper capsule chamber (hollowed box) + colorful capsules inside
    globe_z = STAND_H + CAB_H
    chamber_raw = s3d.box("capsule_chamber", 310, 310, 320)
    chamber_glass = s3d.at(s3d.material(s3d.shell(chamber_raw, 14, open="+Z"), *GLASS), z=globe_z)
    parts.append(chamber_glass)

    with s3d.facets(8):
        for idx, (cx, cy, cz, mat) in enumerate([
            (-60, -40, globe_z + 14, CAP_A),
            (50, -50, globe_z + 14, CAP_B),
            (-10, 55, globe_z + 14, CAP_A),
            (-35, -15, globe_z + 52, CAP_B),
            (25, 10, globe_z + 52, CAP_A),
        ]):
            cap = s3d.at(s3d.material(s3d.sphere(f"prize_capsule_{idx}", 72), *mat), x=cx, y=cy, z=cz)
            parts.append(cap)

    # Cream top lid & plum finial cap
    top_lid = s3d.at(s3d.material(s3d.box("gacha_top_lid", 336, 336, 36), *CREAM), z=globe_z + 320)
    with s3d.facets(10):
        top_dome = s3d.at(s3d.material(s3d.cone("gacha_top_finial", 120, 48, d2=36), *PLUM), z=globe_z + 356)
    parts.extend([top_lid, top_dome])

    return s3d.assembly("plm_vending_gachapon", *parts)
