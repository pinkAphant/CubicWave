"""Casement window: 900 x 1200 opening at sill 900, one hinged leaf.

Laws: materials are set at part birth (before any group — a group's material
would flatten the glass); the hinge is read on the jamb part's named face,
never on a group bbox. Leaf = wood rails + glass pane in a group.
"""
import sand3d as s3d

OW, OH, SILL, T = 900, 1200, 900, 200
FW, FT = 80, 70  # frame rail width / thickness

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


def leaf(w=None, h=None):
    """Stile-and-rail casement leaf with one glass pane; rails FW, inset 20."""
    w = w or (OW - 2 * FW)
    h = h or (OH - 2 * FW)
    rail = lambda n, w_, h_, x=None, z=0: s3d.material(
        s3d.at(s3d.box(n, w_, FT, h_), x=x, z=z), *PINE)
    st_l = rail("stile_l", FW, h, x=-w / 2 + FW / 2)
    st_r = rail("stile_r", FW, h, x=+w / 2 - FW / 2)
    r_t = rail("rail_t", w, FW, z=h - FW)
    r_b = rail("rail_b", w, FW)
    pane = s3d.material(s3d.at(s3d.box("pane", w - 2 * FW - 40, 8, h - 2 * FW - 40),
                                z=FW + 20), *GLASS, opacity=0.4)
    return s3d.group("leaf", s3d.group("rails", st_l, st_r, r_t, r_b), pane)


def build(w=3000, h=3000, t=T):
    panels = wall(w, h, t)
    z0 = SILL
    head = s3d.material(s3d.at(s3d.box("head", OW, FT, FW), z=z0 + OH - FW), *PINE)
    foot = s3d.material(s3d.at(s3d.box("foot", OW, FT, FW), z=z0), *PINE)
    jamb_l = s3d.material(s3d.at(s3d.box("jamb_l", FW, FT, OH - 2 * FW),
                                 x=-OW / 2 + FW / 2, z=z0 + FW), *PINE)
    jamb_r = s3d.material(s3d.at(s3d.box("jamb_r", FW, FT, OH - 2 * FW),
                                 x=+OW / 2 - FW / 2, z=z0 + FW), *PINE)
    door = s3d.at(leaf(), z=z0 + FW)
    s3d.joint("casement_hinge", door, on=s3d.bbox(jamb_l, "+X-Z"),
              axis="Z", range=(0, 90))
    return s3d.assembly("window_casement", panels, head, foot, jamb_l, jamb_r, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/window_casement_900x1200.glb")
