"""Fixed display window: 1800 x 1200 at sill 900 — the shop-glass grade.

No moving parts: white frame, centre mullion, two cool panes, gray wall.
GTA III storefront proportion.
"""
import sand3d as s3d

OW, OH, SILL, T = 1800, 1200, 900, 200
FW, FT = 90, 80
FRAME = ("plastic", "#e9e6da")
GLASS = ("glass", "#a8c8d4")


def wall(w=3000, h=3000, t=T):
    side = (w - OW) / 2
    left = s3d.material(s3d.at(s3d.box("panel_left", side, t, h),
                               x=-(w / 2 - side / 2)), "concrete", color="#9a9a92")
    right = s3d.material(s3d.at(s3d.box("panel_right", side, t, h),
                                x=+(w / 2 - side / 2)), "concrete", color="#9a9a92")
    lintel = s3d.material(s3d.at(s3d.box("lintel", OW, t, h - SILL - OH),
                                 z=SILL + OH), "concrete", color="#9a9a92")
    apron = s3d.material(s3d.at(s3d.box("apron", OW, t, SILL)),
                         "concrete", color="#9a9a92")
    return s3d.group("wall", left, right, lintel, apron)


def build(w=3000, h=3000, t=T):
    panels = wall(w, h, t)
    head = s3d.material(s3d.at(s3d.box("head", OW, FT, FW), z=SILL + OH - FW), *FRAME)
    foot = s3d.material(s3d.at(s3d.box("foot", OW, FT, FW), z=SILL), *FRAME)
    jamb_l = s3d.material(s3d.at(s3d.box("jamb_l", FW, FT, OH - 2 * FW),
                                 x=-OW / 2 + FW / 2, z=SILL + FW), *FRAME)
    jamb_r = s3d.material(s3d.at(s3d.box("jamb_r", FW, FT, OH - 2 * FW),
                                 x=+OW / 2 - FW / 2, z=SILL + FW), *FRAME)
    mull = s3d.material(s3d.at(s3d.box("mullion", FW, FT, OH - 2 * FW),
                               z=SILL + FW), *FRAME)
    pw = OW / 2 - FW - 30
    pane_l = s3d.material(s3d.at(s3d.box("pane_l", pw, 10, OH - 2 * FW - 30),
                                 x=-OW / 4, z=SILL + FW + 15), *GLASS, opacity=0.35)
    pane_r = s3d.material(s3d.at(s3d.box("pane_r", pw, 10, OH - 2 * FW - 30),
                                 x=+OW / 4, z=SILL + FW + 15), *GLASS, opacity=0.35)
    glass = s3d.group("glass", pane_l, pane_r)
    return s3d.assembly("window_fixed", panels, head, foot, jamb_l, jamb_r,
                        mull, glass)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/window_fixed_1800x1200.glb")
