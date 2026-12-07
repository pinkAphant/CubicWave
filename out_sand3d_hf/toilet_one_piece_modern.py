"""Modern skirted one-piece toilet with continuous ceramic body and dual flush buttons."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F5F6F7")
SEAT = ("glossy_plastic", "#FAFBFB")
WATER = ("water", "#82C8DF")
CHROME = ("chrome", "#CFD6DD")
W, D, H = 400, 680, 690


def build():
    with s3d.facets(12):
        body = s3d.loft("continuous_skirted_body",
                        s3d.at(s3d.ellipse(340, 600), y=-40, z=0),
                        s3d.at(s3d.ellipse(370, 630), y=-25, z=180),
                        s3d.at(s3d.ellipse(400, 660), y=-10, z=420))
        body = s3d.material(body, *CERAMIC)
        cavity = s3d.loft("hollowed_modern_basin",
                          s3d.at(s3d.ellipse(180, 240), y=-75, z=245),
                          s3d.at(s3d.ellipse(280, 400), y=-65, z=335),
                          s3d.at(s3d.ellipse(320, 490), y=-45, z=440))
        s3d.cut(body, cavity)
        water = s3d.at(s3d.material(s3d.extrude("basin_water_disc", s3d.ellipse(180, 230), 10), *WATER),
                       y=-75, z=245)
        seat = s3d.at(s3d.material(s3d.extrude("modern_oval_ring_seat", s3d.ellipse(390, 570), 20), *SEAT),
                      y=-45, z=420)
        s3d.cut(seat, s3d.at(s3d.extrude("modern_seat_opening", s3d.ellipse(285, 420), 30),
                             y=-60, z=415))
        lid = s3d.at(s3d.material(s3d.extrude("flat_slim_lid", s3d.ellipse(390, 570), 16), *SEAT),
                     y=-45, z=440)
    support = s3d.at(s3d.material(s3d.box("integrated_tank_support", 300, 170, 26), *CERAMIC),
                     y=245, z=410)
    tank = s3d.at(s3d.material(s3d.chamfer(s3d.box("integrated_low_rear_tank", 390, 190, 234), 20), *CERAMIC),
                  y=245, z=436)
    cap = s3d.at(s3d.material(s3d.chamfer(s3d.box("integrated_tank_cap", 390, 190, 10), 4), *CERAMIC),
                 y=245, z=670)
    with s3d.facets(12):
        large = s3d.at(s3d.material(s3d.cylinder("large_dual_flush_button", 48, 10), *CHROME),
                       x=-38, y=245, z=680)
        small = s3d.at(s3d.material(s3d.cylinder("small_dual_flush_button", 34, 10), *CHROME),
                       x=38, y=245, z=680)
    s3d.joint("seat_hinge", seat, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 98))
    return s3d.assembly("toilet_one_piece_modern", body, support, tank, cap, water,
                        large, small, seat, lid)
