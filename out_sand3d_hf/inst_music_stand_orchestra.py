"""Classic black orchestra conductor sheet-music stand with weighted base and folio."""
import math
import sand3d as s3d

BLACK_METAL = ("painted_metal", "#24272B")
CHROME = ("chrome", "#D0D5DC")
CREAM_PAPER = ("ceramic", "#F3EEDB")
FOLIO_SPINE = ("leather", "#4B2E1E")

W, D, H = 490, 420, 1180


def build():
    parts = []
    with s3d.facets(10):
        base_hub = s3d.at(s3d.material(s3d.cylinder("cast_base_hub", 110, 46), *BLACK_METAL), z=0)
        parts.append(base_hub)
        for idx, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(223 * math.cos(rad))
            fy = round(223 * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.box(f"base_foot_{idx+1}", 36, 190, 18), *BLACK_METAL),
                x=round(fx * 0.50), y=round(fy * 0.50), z=4,
                rz=deg - 90,
            )
            pad = s3d.at(
                s3d.material(s3d.cylinder(f"base_toe_{idx+1}", 46, 26), *BLACK_METAL),
                x=fx, y=fy, z=0,
            )
            parts.extend([foot, pad])

        outer_pole = s3d.at(s3d.material(s3d.cylinder("outer_pole", 34, 524), *BLACK_METAL), z=44)
        collar = s3d.at(s3d.material(s3d.cylinder("clutch_collar", 44, 34), *CHROME), z=564)
        inner_pole = s3d.at(s3d.material(s3d.cylinder("inner_pole", 24, 282), *BLACK_METAL), z=596)
        hinge_yoke = s3d.at(s3d.material(s3d.box("tilt_yoke", 48, 44, 42), *BLACK_METAL), z=874)
        parts.extend([outer_pole, collar, inner_pole, hinge_yoke])

    dz = 910
    yo = -140
    desk_plate = s3d.at(s3d.material(s3d.box("music_desk_plate", 490, 12, 260), *BLACK_METAL), x=0, y=yo, z=dz)
    bottom_lip = s3d.at(s3d.material(s3d.box("music_desk_lip", 490, 48, 12), *BLACK_METAL), x=0, y=yo - 28, z=dz)
    lip_edge = s3d.at(s3d.material(s3d.box("music_desk_lip_front", 490, 10, 18), *BLACK_METAL), x=0, y=yo - 47, z=dz + 10)

    folio_cover = s3d.at(s3d.material(s3d.box("folio_cover", 390, 12, 224), *FOLIO_SPINE), x=0, y=yo - 10, z=dz + 10)
    folio_left = s3d.at(s3d.material(s3d.box("folio_left_page", 180, 14, 210), *CREAM_PAPER), x=-96, y=yo - 21, z=dz + 16)
    folio_right = s3d.at(s3d.material(s3d.box("folio_right_page", 180, 14, 210), *CREAM_PAPER), x=96, y=yo - 21, z=dz + 16)

    desk_group = s3d.group(
        "orchestra_desk_group",
        desk_plate, bottom_lip, lip_edge, folio_cover, folio_left, folio_right,
    )
    desk_group = s3d.at(desk_group, rx=-8)

    hinge = s3d.joint(
        "desk_tilt_hinge",
        desk_group,
        on=s3d.bbox(hinge_yoke, "+Z"),
        kind="revolute",
        axis="X",
        range=(-35, 35),
    )
    parts.append(hinge)

    return s3d.assembly("inst_music_stand_orchestra", *parts)
