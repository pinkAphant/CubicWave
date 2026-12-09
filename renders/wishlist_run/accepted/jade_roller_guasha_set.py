"""White ceramic vanity tray with double-ended jade roller and heart gua-sha stone."""
import sand3d as s3d

TRAY_W = 165
TRAY_D = 115
TRAY_H = 14
TRAY_WALL = 10

CERAMIC = ("ceramic", "#F0EEEA")
JADE = ("marble", "#62B078")
BRASS = ("brass", "#D6B04E")
GUA_SHA = ("marble", "#4E9A64")


def build():
    tray_outer = s3d.at(s3d.material(s3d.box("vanity_tray", TRAY_W, TRAY_D, TRAY_H), *CERAMIC), z=0)
    tray_cav = s3d.at(s3d.box("vanity_tray_cavity", TRAY_W - 2 * TRAY_WALL, TRAY_D - 2 * TRAY_WALL, TRAY_H), x=0, y=0, z=4)
    tray = s3d.cut(tray_outer, tray_cav)

    with s3d.facets(8):
        roller_bar = s3d.at(
            s3d.material(s3d.cylinder("jade_roller_bar", 24, 72), *JADE),
            x=-42, y=-18, z=16, ry=90,
        )
        roller_cap_l = s3d.at(
            s3d.material(s3d.sphere("jade_roller_cap_l", 28), *JADE),
            x=-78, y=-18, z=16,
        )
        roller_cap_r = s3d.at(
            s3d.material(s3d.sphere("jade_roller_cap_r", 28), *JADE),
            x=30, y=-18, z=16,
        )
        brass_collar = s3d.at(
            s3d.material(s3d.cylinder("brass_roller_collar", 26, 10), *BRASS),
            x=-6, y=-18, z=16, ry=90,
        )

    gua_sha = s3d.at(
        s3d.material(s3d.box("heart_gua_sha", 46, 46, 14), *GUA_SHA),
        x=38, y=22, z=4, rz=45,
    )

    return s3d.assembly("jade_roller_guasha_set", tray, roller_bar, roller_cap_l, roller_cap_r, brass_collar, gua_sha)
