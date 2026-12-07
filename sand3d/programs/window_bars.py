"""Rust-style barred window: 900 x 900 opening at sill 1200, five iron bars.

Nothing moves: the security grade. Bars are 30 mm square, pitched evenly on
the lattice, born at base 0 and re-seated once after the join (at(z=) places
the base — build them low, move them last).
"""
import sand3d as s3d

OW, OH, SILL, T = 900, 900, 1200, 200
FW, FT = 70, 70
IRON = ("steel", "#33363a")


def wall(w=3000, h=3000, t=T):
    side = (w - OW) / 2
    left = s3d.material(s3d.at(s3d.box("panel_left", side, t, h),
                               x=-(w / 2 - side / 2)), "concrete", color="#8f8b80")
    right = s3d.material(s3d.at(s3d.box("panel_right", side, t, h),
                                x=+(w / 2 - side / 2)), "concrete", color="#8f8b80")
    lintel = s3d.material(s3d.at(s3d.box("lintel", OW, t, h - SILL - OH),
                                 z=SILL + OH), "concrete", color="#8f8b80")
    apron = s3d.material(s3d.at(s3d.box("apron", OW, t, SILL)),
                         "concrete", color="#8f8b80")
    return s3d.group("wall", left, right, lintel, apron)


def bars(n=5):
    part = None
    pitch = OW / n
    for i in range(n):
        bar = s3d.material(s3d.at(s3d.box("bar", 30, 30, OH - 2 * FW),
                                  x=-OW / 2 + pitch * (i + 0.5)), *IRON)
        part = bar if part is None else s3d.join(part, bar)
    return s3d.at(part, z=SILL + FW)  # join rebases the frame; seat last


def build(w=3000, h=3000, t=T):
    panels = wall(w, h, t)
    head = s3d.material(s3d.at(s3d.box("head", OW, FT, FW), z=SILL + OH - FW), *IRON)
    foot = s3d.material(s3d.at(s3d.box("foot", OW, FT, FW), z=SILL), *IRON)
    jamb_l = s3d.material(s3d.at(s3d.box("jamb_l", FW, FT, OH - 2 * FW),
                                 x=-OW / 2 + FW / 2, z=SILL + FW), *IRON)
    jamb_r = s3d.material(s3d.at(s3d.box("jamb_r", FW, FT, OH - 2 * FW),
                                 x=+OW / 2 - FW / 2, z=SILL + FW), *IRON)
    cage = bars()
    return s3d.assembly("window_bars", panels, head, foot, jamb_l, jamb_r, cage)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/window_bars_900x900.glb")
