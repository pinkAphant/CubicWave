"""RuneScape medieval wooden merchant cart: 1680 x 3240 x 1540 mm.

Authored in sand3d mm Z-up with front draft shafts at -Y (-1860) and tailgate at
+Y (+1380), seated on iron wheel rims at Z = 0. Hand-crafted medieval oak wagon
with large 8-spoke wooden wheels & forged iron tires, flared slatted timber bed,
twin draft shafts with cross-yoke, iron corner brackets, hanging front lantern,
and wooden cargo barrels & crates inside the bed.
"""
import math
import sand3d as s3d

OAK_LIGHT = ("oak", "#8A603B")
OAK_DARK = ("walnut", "#5D3E24")
IRON = ("steel", "#2E3238")
BRASS = ("brass", "#B88C34")
LANTERN_GLOW = ("light", "#FFBA42")
CANVAS = ("fabric", "#D4C6A8")

WHEEL_D = 1040
WHEEL_R = WHEEL_D // 2
WHEEL_W = 105
AXLE_Y = 160
TRACK_X = 760


def _make_spoked_wheel(tag: str, side: int):
    """Large medieval 8-spoke wooden cartwheel with forged iron rim band and hub."""
    cx = side * TRACK_X
    ry = 90 if side > 0 else -90
    x_in = cx - side * (WHEEL_W // 2)

    # Outer forged iron tire band + wooden felloe rim (hollowed with cut)
    iron_outer = s3d.at(s3d.cylinder(f"{tag}_iron_o", WHEEL_D, WHEEL_W), x=x_in, y=AXLE_Y, z=WHEEL_R, ry=ry)
    iron_inner = s3d.at(s3d.cylinder(f"{tag}_iron_i", WHEEL_D - 36, WHEEL_W + 20), x=x_in - side * 10, y=AXLE_Y, z=WHEEL_R, ry=ry)
    iron_band = s3d.material(s3d.cut(iron_outer, iron_inner), *IRON)

    wood_outer = s3d.at(s3d.cylinder(f"{tag}_felloe_o", WHEEL_D - 36, WHEEL_W - 12), x=x_in + side * 6, y=AXLE_Y, z=WHEEL_R, ry=ry)
    wood_inner = s3d.at(s3d.cylinder(f"{tag}_felloe_i", WHEEL_D - 156, WHEEL_W + 20), x=x_in - side * 10, y=AXLE_Y, z=WHEEL_R, ry=ry)
    felloe = s3d.material(s3d.cut(wood_outer, wood_inner), *OAK_DARK)

    # Turned wooden hub + iron hub cap rings
    hub = s3d.material(s3d.at(s3d.cylinder(f"{tag}_hub", 210, 175), x=cx - side * 85, y=AXLE_Y, z=WHEEL_R, ry=ry), *OAK_DARK)
    hub_cap = s3d.material(s3d.at(s3d.cylinder(f"{tag}_hubcap", 120, 32), x=cx + side * 85, y=AXLE_Y, z=WHEEL_R, ry=ry), *IRON)

    # 8 wooden spokes radiating from hub to felloe
    spokes = []
    for i in range(8):
        ang = math.radians(i * 45)
        sy = AXLE_Y + math.cos(ang) * 260
        sz = WHEEL_R + math.sin(ang) * 260
        sp = s3d.material(s3d.box(f"{tag}_spoke_{i}", 52, 410, 52), *OAK_LIGHT)
        sp = s3d.at(sp, x=cx, y=sy, z=sz, rx=math.degrees(ang))
        spokes.append(sp)

    return s3d.group(tag, iron_band, felloe, hub, hub_cap, *spokes)


def build():
    s3d.facets(16)
    parts = []

    # 1. Heavy timber axle beam & undercarriage chassis rails
    undercarriage = [
        s3d.material(s3d.at(s3d.box("main_axle_beam", 1480, 130, 130), y=AXLE_Y, z=WHEEL_R - 65), *OAK_DARK),
        s3d.material(s3d.at(s3d.box("axle_iron_strap_l", 42, 146, 146), x=580, y=AXLE_Y, z=WHEEL_R - 73), *IRON),
        s3d.material(s3d.at(s3d.box("axle_iron_strap_r", 42, 146, 146), x=-580, y=AXLE_Y, z=WHEEL_R - 73), *IRON),
    ]
    # Twin longitudinal chassis beams extending forward into draft shafts (y = -1860 .. +1340)
    for k, sx in enumerate((1, -1)):
        shaft = s3d.material(s3d.at(s3d.box(f"draft_shaft_{k}", 78, 3200, 86), x=sx * 465, y=-260, z=585), *OAK_DARK)
        undercarriage.append(shaft)
    # Cross-yoke & front resting prop leg (keeps cart level when parked)
    yoke = s3d.material(s3d.at(s3d.box("draft_yoke", 1040, 74, 68), y=-1680, z=595), *OAK_LIGHT)
    prop_l = s3d.material(s3d.at(s3d.box("park_leg_l", 64, 64, 585), x=465, y=-760, z=0), *OAK_DARK)
    prop_r = s3d.material(s3d.at(s3d.box("park_leg_r", 64, 64, 585), x=-465, y=-760, z=0), *OAK_DARK)
    undercarriage.extend([yoke, prop_l, prop_r])
    parts.append(s3d.group("undercarriage", *undercarriage))

    # 2. Slatted wooden cargo bed (y = -760 .. +1340, z = 670 .. 1260)
    bed = []
    # Floor planks
    for p_idx in range(7):
        px = -540 + p_idx * 180
        plank = s3d.material(s3d.at(s3d.box(f"floor_plank_{p_idx}", 168, 2100, 42), x=px, y=290, z=670), *OAK_LIGHT)
        bed.append(plank)

    # Flared side walls (3 horizontal rails + 4 vertical corner/side stakes per side)
    for k, sx in enumerate((1, -1)):
        for r_idx, (rz, rx_off) in enumerate(((790, 635), (960, 665), (1130, 695))):
            rail = s3d.material(s3d.at(s3d.box(f"side_rail_{k}_{r_idx}", 42, 2120, 125), x=sx * rx_off, y=290, z=rz, ry=sx * 10), *OAK_LIGHT)
            bed.append(rail)
        for st_idx, sy in enumerate((-720, -40, 640, 1300)):
            stake = s3d.material(s3d.at(s3d.box(f"side_stake_{k}_{st_idx}", 62, 62, 630), x=sx * 645, y=sy, z=670, ry=sx * 10), *OAK_DARK)
            bed.append(stake)
        # Iron wheel-rub guard plates on outer bed rail
        rub = s3d.material(s3d.at(s3d.box(f"wheel_rub_iron_{k}", 18, 420, 140), x=sx * 668, y=AXLE_Y, z=810), *IRON)
        bed.append(rub)

    # Front headboard & rear hinged tailgate with iron strap hinges
    headboard = s3d.material(s3d.at(s3d.box("front_headboard", 1280, 46, 560), y=-740, z=710), *OAK_LIGHT)
    tailgate = s3d.material(s3d.at(s3d.box("rear_tailgate", 1280, 46, 480), y=1325, z=710), *OAK_LIGHT)
    bed.extend([headboard, tailgate])
    for k, sx in enumerate((1, -1)):
        hinge = s3d.material(s3d.at(s3d.box(f"tail_hinge_{k}", 48, 22, 340), x=sx * 440, y=1352, z=740), *IRON)
        corner_f = s3d.material(s3d.at(s3d.box(f"front_bracket_{k}", 85, 85, 110), x=sx * 655, y=-740, z=1150), *IRON)
        corner_r = s3d.material(s3d.at(s3d.box(f"rear_bracket_{k}", 85, 85, 110), x=sx * 655, y=1325, z=1100), *IRON)
        bed.extend([hinge, corner_f, corner_r])
    parts.append(s3d.group("timber_bed", *bed))

    # 3. Hanging iron lantern on front-left corner post (reaches z = 1540 mm) + cargo barrels & crates
    props = []
    l_post = s3d.material(s3d.at(s3d.box("lantern_post", 48, 48, 360), x=660, y=-740, z=1180), *IRON)
    l_arm = s3d.material(s3d.at(s3d.box("lantern_arm", 42, 220, 32), x=660, y=-830, z=1508), *IRON)
    l_cap = s3d.material(s3d.at(s3d.cone("lantern_cap", 160, 24, 75), x=660, y=-920, z=1425), *IRON)
    l_glow = s3d.material(s3d.at(s3d.cylinder("lantern_glass", 112, 130), x=660, y=-920, z=1295), *LANTERN_GLOW)
    l_base = s3d.material(s3d.at(s3d.cylinder("lantern_base", 136, 26), x=660, y=-920, z=1270), *IRON)
    props.extend([l_post, l_arm, l_cap, l_glow, l_base])

    # Merchant cargo: two oak barrels with iron hoops, a supply crate, and a rolled canvas tarp
    for b_idx, (bx, by) in enumerate(((-280, -240), (260, -180))):
        barrel = s3d.material(s3d.at(s3d.cylinder(f"cargo_barrel_{b_idx}", 460, 680), x=bx, y=by, z=712), *OAK_DARK)
        hoop_b = s3d.material(s3d.at(s3d.cylinder(f"barrel_hoop_b_{b_idx}", 476, 36), x=bx, y=by, z=840), *IRON)
        hoop_t = s3d.material(s3d.at(s3d.cylinder(f"barrel_hoop_t_{b_idx}", 476, 36), x=bx, y=by, z=1220), *IRON)
        props.extend([barrel, hoop_b, hoop_t])

    crate = s3d.material(s3d.at(s3d.box("cargo_crate", 560, 620, 480), x=220, y=680, z=712), *OAK_LIGHT)
    crate_band = s3d.material(s3d.at(s3d.box("crate_iron_trim", 580, 640, 46), x=220, y=680, z=930), *IRON)
    tarp = s3d.material(s3d.at(s3d.cylinder("rolled_canvas", 260, 1080), x=-320, y=720, z=842, rx=90), *CANVAS)
    props.extend([crate, crate_band, tarp])
    parts.append(s3d.group("lantern_and_cargo", *props))

    # 4. Two large 8-spoke medieval wooden cartwheels
    parts.append(_make_spoked_wheel("wheel_l", 1))
    parts.append(_make_spoked_wheel("wheel_r", -1))

    return s3d.assembly("mashup_runescape_wooden_cart", *parts)


if __name__ == "__main__":
    s3d.export(build(), "mashup_runescape_wooden_cart.glb")
