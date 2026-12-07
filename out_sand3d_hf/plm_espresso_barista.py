"""Brushed steel and plum-enamel Italian lever espresso machine with portafilter, revolute pull-lever, and cups."""
import sand3d as s3d

STEEL = ("brushed_steel", "#BFC5CE")
PLUM = ("glossy_plastic", "#5E214D")
BRASS = ("brass", "#D5A84E")
WALNUT = ("walnut", "#4A2C22")
CERAMIC = ("ceramic", "#7D346A")
CREAM = ("ceramic", "#F0E9DF")

BODY_W = 340
BODY_D = 380
TRAY_H = 56
MAIN_H = 310


def build():
    parts = []
    # Drip tray base with carved basin cavity + perforated steel grate
    tray_raw = s3d.box("drip_tray_base", BODY_W, BODY_D, TRAY_H)
    tray_cut = s3d.at(s3d.box("drip_basin_cut", BODY_W - 36, 140, 28), x=0, y=-BODY_D // 2 + 86, z=TRAY_H - 28)
    drip_tray = s3d.at(s3d.material(s3d.cut(tray_raw, tray_cut), *STEEL), z=0)
    parts.append(drip_tray)

    # Rear boiler housing & plum-enamel side panels
    boiler_body = s3d.at(
        s3d.material(s3d.box("boiler_housing", BODY_W - 24, BODY_D - 130, MAIN_H), *PLUM),
        x=0, y=55, z=TRAY_H
    )
    front_face = s3d.at(
        s3d.material(s3d.box("front_steel_apron", BODY_W - 36, 28, MAIN_H - 18), *STEEL),
        x=0, y=-60, z=TRAY_H + 9
    )
    parts.extend([boiler_body, front_face])

    with s3d.facets(12):
        # Group head & brass portafilter with walnut handle
        group_head = s3d.at(
            s3d.material(s3d.cylinder("brass_group_head", 94, 72), *BRASS),
            x=0, y=-120, z=TRAY_H + 175
        )
        portafilter_basket = s3d.at(
            s3d.material(s3d.cylinder("portafilter_basket", 76, 44), *STEEL),
            x=0, y=-120, z=TRAY_H + 131
        )
        portafilter_handle = s3d.at(
            s3d.at(s3d.material(s3d.cylinder("portafilter_handle", 28, 150), *WALNUT), rx=90),
            x=0, y=-150, z=TRAY_H + 140
        )
        parts.extend([group_head, portafilter_basket, portafilter_handle])

        # Articulated revolute pull-lever on group head (revolute around X)
        lever_z = TRAY_H + 247
        lever_mount = s3d.at(s3d.material(s3d.cylinder("lever_pivot_cap", 46, 36), *BRASS), x=0, y=-120, z=lever_z)
        lever_shaft = s3d.at(s3d.material(s3d.cylinder("lever_steel_rod", 16, 190), *STEEL), x=0, y=-120, z=lever_z + 36, rx=-15)
        lever_knob = s3d.at(s3d.material(s3d.cylinder("lever_walnut_grip", 34, 68), *WALNUT), x=0, y=-72, z=lever_z + 200, rx=-15)
        lever_grp = s3d.group("espresso_pull_lever", lever_mount, lever_shaft, lever_knob)
        parts.append(s3d.joint("lever_pull", lever_grp, on=s3d.bbox(group_head, "+Z"), kind="revolute", axis="X", range=(0, 75)))

        # Dual pressure gauges on front apron
        for idx, gx in enumerate([-92, 92]):
            gauge = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"pressure_gauge_{idx}", 56, 22), *BRASS), rx=90), x=gx, y=-68, z=TRAY_H + 215)
            dial = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"gauge_dial_{idx}", 42, 10), *CREAM), rx=90), x=gx, y=-84, z=TRAY_H + 222)
            parts.extend([gauge, dial])

        # Steam wand on right (+X)
        wand = s3d.at(s3d.material(s3d.cylinder("steam_wand", 14, 150), *STEEL), x=115, y=-95, z=TRAY_H + 95, rx=-18)
        parts.append(wand)

        # Two plum ceramic espresso cups on top cup-warmer deck
        deck_z = TRAY_H + MAIN_H
        for idx, cx in enumerate([-72, 72]):
            cup_raw = s3d.cylinder(f"espresso_cup_{idx}", 64, 58)
            cup = s3d.at(s3d.material(s3d.shell(cup_raw, 10, open="+Z"), *CERAMIC), x=cx, y=60, z=deck_z)
            parts.append(cup)

    return s3d.assembly("plm_espresso_barista", *parts)
