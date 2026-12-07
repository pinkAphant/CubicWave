"""Lightweight chrome folding practice music stand with open songbook on tilt hinge."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4D9DF")
DARK_RUBBER = ("rubber", "#22252A")
PAPER = ("ceramic", "#F7F5EE")
COVER = ("painted_metal", "#2E547A")
DARK_INK = ("painted_metal", "#2A2D32")

W, D, H = 440, 380, 1120


def build():
    parts = []
    with s3d.facets(6):
        hub = s3d.at(s3d.material(s3d.cylinder("tripod_hub", 34, 52), *CHROME), z=140)
        parts.append(hub)

        leg_r = 215
        for idx, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            lx = round(leg_r * math.cos(rad))
            ly = round(leg_r * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_foot_{idx+1}", 24, 18), *DARK_RUBBER),
                x=lx, y=ly, z=0,
            )
            parts.append(foot)
            dx, dy, dz = -lx, -ly, 150
            length = round(math.hypot(math.hypot(dx, dy), dz)) + 12
            yaw = round(math.degrees(math.atan2(dy, dx)), 2)
            pitch = round(math.degrees(math.atan2(math.hypot(dx, dy), dz)), 2)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{idx+1}", 14, length), *CHROME),
                x=lx, y=ly, z=10,
                ry=pitch, rz=yaw,
            )
            parts.append(leg)

        lower_pole = s3d.at(s3d.material(s3d.cylinder("lower_shaft", 22, 470), *CHROME), z=186)
        clutch = s3d.at(s3d.material(s3d.cylinder("clutch_collar", 30, 36), *DARK_RUBBER), z=650)
        upper_pole = s3d.at(s3d.material(s3d.cylinder("upper_shaft", 16, 200), *CHROME), z=680)
        hinge_block = s3d.at(s3d.material(s3d.box("tilt_knuckle", 36, 36, 36), *CHROME), z=874)
        parts.extend([lower_pole, clutch, upper_pole, hinge_block])

    # Folding open-back desk cradle + songbook on tilt hinge (y shifted by -140 so rx=-8 centers at y=0)
    desk_z = 902
    yo = -140
    left_rail = s3d.at(s3d.material(s3d.box("desk_left_rail", 14, 14, 180), *CHROME), x=-213, y=yo, z=desk_z + 14)
    right_rail = s3d.at(s3d.material(s3d.box("desk_right_rail", 14, 14, 180), *CHROME), x=213, y=yo, z=desk_z + 14)
    top_rail = s3d.at(s3d.material(s3d.box("desk_top_rail", 440, 14, 14), *CHROME), x=0, y=yo, z=desk_z + 194)
    bot_rail = s3d.at(s3d.material(s3d.box("desk_bottom_rail", 440, 14, 14), *CHROME), x=0, y=yo, z=desk_z)
    mid_bar = s3d.at(s3d.material(s3d.box("desk_mid_strut", 412, 12, 14), *CHROME), x=0, y=yo, z=desk_z + 96)
    spine_bar = s3d.at(s3d.material(s3d.box("desk_spine_strut", 16, 12, 180), *CHROME), x=0, y=yo, z=desk_z + 14)

    ledge = s3d.at(s3d.material(s3d.box("desk_ledge", 440, 46, 12), *CHROME), x=0, y=yo - 28, z=desk_z)
    lip_tip = s3d.at(s3d.material(s3d.box("desk_lip_stop", 440, 12, 22), *CHROME), x=0, y=yo - 45, z=desk_z + 10)

    cover_back = s3d.at(s3d.material(s3d.box("songbook_cover", 320, 10, 175), *COVER), x=0, y=yo - 10, z=desk_z + 10)
    left_page = s3d.at(s3d.material(s3d.box("songbook_left_page", 146, 14, 164), *PAPER), x=-77, y=yo - 20, z=desk_z + 14)
    right_page = s3d.at(s3d.material(s3d.box("songbook_right_page", 146, 14, 164), *PAPER), x=77, y=yo - 20, z=desk_z + 14)
    page_clip = s3d.at(s3d.material(s3d.box("page_retainer_clip", 24, 12, 24), *DARK_INK), x=0, y=yo - 29, z=desk_z + 12)

    desk_group = s3d.group(
        "folding_desk_group",
        left_rail, right_rail, top_rail, bot_rail, mid_bar, spine_bar,
        ledge, lip_tip, cover_back, left_page, right_page, page_clip,
    )
    desk_group = s3d.at(desk_group, rx=-8)

    hinge = s3d.joint(
        "desk_tilt_hinge",
        desk_group,
        on=s3d.bbox(hinge_block, "+Z"),
        kind="revolute",
        axis="X",
        range=(-30, 30),
    )
    parts.append(hinge)

    return s3d.assembly("inst_music_stand_folding", *parts)
