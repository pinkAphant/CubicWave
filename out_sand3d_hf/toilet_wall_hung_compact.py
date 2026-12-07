"""Compact wall-hung faceted ceramic toilet with deep bowl and coaxial seat and lid."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F5F6")
SEAT = ("glossy_plastic", "#F8F9FA")
WATER = ("water", "#80C6DD")
CHROME = ("chrome", "#CED5DC")
W, D, H = 380, 560, 420


def build():
    with s3d.facets(12):
        body = s3d.loft("cantilevered_d_bowl",
                        s3d.at(s3d.ellipse(230, 300), y=30, z=120),
                        s3d.at(s3d.ellipse(340, 490), y=0, z=230),
                        s3d.at(s3d.ellipse(380, 560), z=390))
        body = s3d.material(body, *CERAMIC)
        cavity = s3d.loft("deep_bowl_cavity",
                          s3d.at(s3d.ellipse(180, 250), y=-35, z=235),
                          s3d.at(s3d.ellipse(290, 420), y=-25, z=325),
                          s3d.at(s3d.ellipse(320, 470), y=-20, z=410))
        s3d.cut(body, cavity)
        mount = s3d.at(s3d.material(s3d.box("wall_mount_block", 300, 24, 386), *CERAMIC),
                       y=262, z=0)
        water = s3d.at(s3d.material(s3d.extrude("interior_water_disc", s3d.ellipse(180, 240), 10), *WATER),
                       y=-35, z=235)
        seat = s3d.at(s3d.material(s3d.extrude("open_ring_seat", s3d.ellipse(380, 550), 20), *SEAT),
                      z=390)
        s3d.cut(seat, s3d.at(s3d.extrude("seat_opening", s3d.ellipse(275, 390), 30),
                             y=-25, z=385))
        lid = s3d.at(s3d.material(s3d.extrude("solid_cover_lid", s3d.ellipse(370, 540), 10), *SEAT),
                     z=410)
        flush = s3d.at(s3d.material(s3d.box("concealed_tank_flush_plate", 180, 12, 100), *CHROME),
                       y=244, z=280)
    s3d.joint("seat_hinge", seat, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 98))
    return s3d.assembly("toilet_wall_hung_compact", body, mount, water, flush, seat, lid)
