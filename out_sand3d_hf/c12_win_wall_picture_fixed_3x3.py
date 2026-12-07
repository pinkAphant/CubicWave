"""C12 3000x240x3000 mm contemporary floor-to-lintel fixed picture window wall seated at z=0: sage pine wall framing a 2200x2100 mm clear glazed bay at z=350..2450 (fixed non-operable picture glazing, no moving sash) with slim walnut mullions and translucent glass."""
import sand3d as s3d

W, T, H = 3000, 240, 3000
OW, OH, OZ = 2200, 2100, 350        # clear glazed bay

PINE = ("pine", "#95a193")
WALNUT = ("walnut", "#5c3b23")
GLASS = ("glass", "#9ed0ec")


def build():
    pier_w = (W - OW) / 2
    piers = [s3d.material(s3d.at(s3d.box("picture_pier", pier_w, T, H),
                                  x=sx * (W / 2 - pier_w / 2), z=0), *PINE)
             for sx in (-1, 1)]
    apron = s3d.material(s3d.at(s3d.box("picture_apron_wall", OW, T, OZ), z=0), *PINE)
    lintel = s3d.material(s3d.at(s3d.box("picture_lintel", OW, T, H - OZ - OH),
                                  z=OZ + OH), *PINE)

    # slim walnut perimeter frame and architectural mullions
    fj = 60
    jambs = [s3d.material(s3d.at(s3d.box("walnut_jamb", fj, T - 40, OH),
                                  x=sx * (OW / 2 - fj / 2), z=OZ), *WALNUT)
             for sx in (-1, 1)]
    head = s3d.material(s3d.at(s3d.box("walnut_head", OW - 2 * fj, T - 40, fj),
                                z=OZ + OH - fj), *WALNUT)
    sill = s3d.material(s3d.at(s3d.box("walnut_sill", OW - 2 * fj, T - 40, fj),
                                z=OZ), *WALNUT)
    lite_w = (OW - 2 * fj - 2 * 56) / 3          # three ~672 mm lites
    mullions = [s3d.material(s3d.at(s3d.box("walnut_mullion", 56, T - 60,
                                            OH - 2 * fj),
                                     x=sx * (lite_w / 2 + 28), z=OZ + fj), *WALNUT)
                for sx in (-1, 1)]
    panes = [s3d.material(s3d.at(s3d.box("picture_pane", lite_w, 14, OH - 2 * fj),
                                  x=mx, z=OZ + fj), *GLASS, opacity=0.42)
             for mx in (-(lite_w + 56), 0, lite_w + 56)]
    return s3d.assembly("c12_win_wall_picture_fixed_3x3", *piers, apron, lintel,
                        *jambs, head, sill, *mullions, *panes)
