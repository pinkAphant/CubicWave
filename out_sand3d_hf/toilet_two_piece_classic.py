"""Classic two-piece toilet with elongated hollow bowl, chamfered cistern and side lever."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F5F6")
SEAT = ("glossy_plastic", "#F8F9FA")
WATER = ("water", "#7EC4DC")
CHROME = ("chrome", "#CED5DC")
W, D, H = 440, 700, 780


def build():
    parts = []
    with s3d.facets(12):
        pedestal = s3d.revolve("sculpted_pedestal_base", s3d.poly([
            (0, 0), (155, 0), (155, 30), (125, 55), (105, 190),
            (130, 240), (145, 270), (0, 270)]))
        parts.append(s3d.at(s3d.material(pedestal, *CERAMIC), y=15, z=0))
        bowl = s3d.loft("elongated_ceramic_bowl",
                        s3d.at(s3d.ellipse(270, 350), y=-30, z=210),
                        s3d.at(s3d.ellipse(370, 540), y=-70, z=310),
                        s3d.at(s3d.ellipse(400, 600), y=-50, z=410))
        bowl = s3d.material(bowl, *CERAMIC)
        cavity = s3d.loft("elongated_trap_cavity",
                          s3d.at(s3d.ellipse(180, 240), y=-85, z=235),
                          s3d.at(s3d.ellipse(280, 390), y=-85, z=330),
                          s3d.at(s3d.ellipse(320, 470), y=-75, z=430))
        s3d.cut(bowl, cavity)
        parts.append(bowl)
        parts.append(s3d.at(s3d.material(s3d.extrude("trap_water_disc", s3d.ellipse(180, 230), 10), *WATER),
                            y=-85, z=235))
        seat = s3d.at(s3d.material(s3d.extrude("oval_open_ring_seat", s3d.ellipse(360, 440), 24), *SEAT),
                      y=-90, z=410)
        s3d.cut(seat, s3d.at(s3d.extrude("oval_seat_opening", s3d.ellipse(265, 340), 34),
                             y=-100, z=405))
        lid = s3d.at(s3d.material(s3d.extrude("solid_oval_lid", s3d.ellipse(365, 445), 22), *SEAT),
                     y=-90, z=434)
    tank = s3d.at(s3d.material(s3d.chamfer(s3d.box("rectangular_cistern", 420, 200, 350), 16), *CERAMIC),
                  y=247, z=410)
    s3d.cut(tank, s3d.at(s3d.box("cistern_inner_cavity", 380, 160, 340), y=247, z=430))
    cap = s3d.at(s3d.material(s3d.chamfer(s3d.box("beveled_tank_cap", 440, 200, 20), 8), *CERAMIC),
                 y=247, z=760)
    parts.extend((tank, cap))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.wire("chrome_side_flush_lever", [
            (205, 160, 710), (205, 125, 710), (205, 110, 680)], 16), *CHROME))
    s3d.joint("seat_hinge", seat, on=s3d.bbox(bowl, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(bowl, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 98))
    return s3d.assembly("toilet_two_piece_classic", *parts, seat, lid)
