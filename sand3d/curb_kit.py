"""Shared Gold Standard curb constants and geometry helpers (sidewalk_3x6 spec)."""
import math

import sand3d as s3d

STREET = 6000
ACROSS = 3000
H = 150
BAND = 500
CH = 30
JW = 40
JD = 20
CONCRETE = "concrete"
CURB = ("concrete", "#8f8d88")


def straight_deck_profile(across=ACROSS, band=BAND, h=H, ch=CH):
    return s3d.poly([
        (0, -across / 2),
        (0, across / 2 - band),
        (h, across / 2 - band),
        (h, -(across / 2 - ch)),
        (h - ch, -across / 2),
    ])


def curb_band_profile(across=ACROSS, band=BAND, h=H, ch=CH):
    return s3d.poly([
        (0, across / 2 - band),
        (0, across / 2),
        (h - ch, across / 2),
        (h, across / 2 - ch),
        (h, across / 2 - band),
    ])


def straight_deck(name="pavement_deck", length=STREET, across=ACROSS, band=BAND, h=H, ch=CH):
    deck = s3d.extrude(name, straight_deck_profile(across, band, h, ch), length)
    s3d.at(deck, ry=-90)
    s3d.at(deck, x=length / 2)
    return s3d.material(deck, CONCRETE)


def straight_curb_band(name="curb_band", length=STREET, across=ACROSS, band=BAND, h=H, ch=CH, x_max=None):
    band_obj = s3d.extrude(name, curb_band_profile(across, band, h, ch), length)
    s3d.at(band_obj, ry=-90)
    s3d.at(band_obj, x=length / 2 if x_max is None else x_max)
    return s3d.material(band_obj, *CURB)


def cut_straight_joints(deck, length=STREET, across=ACROSS, band=BAND, h=H, jw=JW, jd=JD,
                        stations=(-1500, 0, 1500)):
    tools = [
        s3d.at(
            s3d.box(f"joint_{i + 1}", jw, across - band, jd),
            x=xc,
            y=-band / 2 - 20,
            z=h - jd,
        )
        for i, xc in enumerate(stations)
    ]
    tools.append(s3d.at(s3d.box("joint_long", length + 40, jw, jd), x=0, y=0, z=h - jd))
    return s3d.cut(deck, *tools)


def corner_flag_joints(deck, reach=2540, offset=-250, h=H, jw=JW, jd=JD):
    return s3d.cut(
        deck,
        s3d.at(s3d.box("joint_x0", jw, reach, jd), x=0, y=offset, z=h - jd),
        s3d.at(s3d.box("joint_y0", reach, jw, jd), x=offset, y=0, z=h - jd),
    )


def chamfer_corner_back_edge(deck, corner=(-ACROSS / 2, -ACROSS / 2), h=H, ch=CH):
    return s3d.split(deck, s3d.Frame((corner[0], corner[1], h - ch), (-1, -1, 1)), keep="below")


def chamfer_12gon_curb_band(name="corner_band", center=(-1500, -1500), r_out=3000, r_in=2500,
                            h=H, ch=CH):
    disk = s3d.at(s3d.extrude(name, s3d.polygon(12, 2 * r_out), h), x=center[0], y=center[1])
    disk = s3d.chamfer(disk, ch * math.cos(math.radians(15)), edges="top", d2=ch)
    inner = s3d.at(s3d.extrude("inner", s3d.polygon(12, 2 * r_in), h + 40),
                   x=center[0], y=center[1], z=-20)
    quad = s3d.at(s3d.box("quad", r_out + 200, r_out + 200, h + 40),
                  x=center[0] + (r_out + 200) / 2, y=center[1] + (r_out + 200) / 2, z=-20)
    return s3d.material(s3d.intersect(s3d.cut(disk, inner), quad), *CURB)
