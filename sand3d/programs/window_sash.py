"""Double-hung sash window: 900 x 1500 opening at sill 750, lower sash slides.

Prismatic joint on the frame foot's top face (+Z): the lower sash rises
0-675 mm behind the fixed upper sash; meeting rails overlap at rest, so the
opening never gapes. Materials at part birth; hinge faces read on parts.
"""
import sand3d as s3d

OW, OH, SILL, T = 900, 1500, 750, 200
FW, FT = 70, 60
SH = 750  # sash height; rest overlap of meeting rails = 2*FW - ... = 75 by build

PINE, GLASS = ("pine", "#f5f2e8"), ("glass", "#bcd9e2")


def wall(w=3000, h=3000, t=T):
    side = (w - OW) / 2
    left = s3d.material(s3d.at(s3d.box("panel_left", side, t, h),
                               x=-(w / 2 - side / 2)), "concrete", color="#e8e2d4")
    right = s3d.material(s3d.at(s3d.box("panel_right", side, t, h),
                                x=+(w / 2 - side / 2)), "concrete", color="#e8e2d4")
    lintel = s3d.material(s3d.at(s3d.box("lintel", OW, t, h - SILL - OH),
                                 z=SILL + OH), "concrete", color="#e8e2d4")
    apron = s3d.material(s3d.at(s3d.box("apron", OW, t, SILL)),
                         "concrete", color="#e8e2d4")
    return s3d.group("wall", left, right, lintel, apron)


def sash(name, w=OW - 2 * FW, h=SH):
    rail = lambda n, w_, h_, x=None, z=0: s3d.material(
        s3d.at(s3d.box(n, w_, FT - 10, h_), x=x, z=z), *PINE)
    st_l = rail("stile_l", FW, h, x=-w / 2 + FW / 2)
    st_r = rail("stile_r", FW, h, x=+w / 2 - FW / 2)
    r_t = rail("rail_t", w, FW, z=h - FW)
    r_b = rail("rail_b", w, FW)
    pane = s3d.material(s3d.at(s3d.box("pane", w - 2 * FW - 30, 6, h - 2 * FW - 30),
                                z=FW + 15), *GLASS, opacity=0.4)
    return s3d.group(name, s3d.group("rails", st_l, st_r, r_t, r_b), pane)


def build(w=3000, h=3000, t=T):
    panels = wall(w, h, t)
    z0 = SILL
    head = s3d.material(s3d.at(s3d.box("head", OW, FT, FW), z=z0 + OH - FW), *PINE)
    foot = s3d.material(s3d.at(s3d.box("foot", OW, FT, FW), z=z0), *PINE)
    jamb_l = s3d.material(s3d.at(s3d.box("jamb_l", FW, FT, OH - 2 * FW),
                                 x=-OW / 2 + FW / 2, z=z0 + FW), *PINE)
    jamb_r = s3d.material(s3d.at(s3d.box("jamb_r", FW, FT, OH - 2 * FW),
                                 x=+OW / 2 - FW / 2, z=z0 + FW), *PINE)
    upper = s3d.at(sash("sash_upper"), z=z0 + OH - SH)   # fixed top sash
    lower = s3d.at(sash("sash_lower"), z=z0 + FW)        # rises behind it
    s3d.joint("sash_slide", lower, on=s3d.bbox(foot, "+Z"),
              kind="prismatic", axis="Z", range=(0, OH - 2 * FW - SH - 5))
    return s3d.assembly("window_sash", panels, head, foot, jamb_l, jamb_r,
                        upper, lower)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/window_sash_900x1500.glb")
