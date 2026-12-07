"""Victorian high-tank toilet with fluted pedestal, brass flush pipe and pull chain."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F2EFE8")
WATER = ("water", "#7CC1D9")
OAK = ("oak", "#8F6038")
BRASS = ("brass", "#CCA03D")
W, D, H = 480, 680, 1980


def build():
    parts = []
    with s3d.facets(12):
        pedestal = s3d.revolve("fluted_ceramic_pedestal", s3d.poly([
            (0, 0), (150, 0), (150, 30), (120, 50), (105, 220),
            (135, 260), (150, 300), (0, 300)]))
        parts.append(s3d.at(s3d.material(pedestal, *CERAMIC), y=20, z=0))
        bowl = s3d.loft("hollowed_round_bowl",
                        s3d.at(s3d.ellipse(260, 330), y=10, z=220),
                        s3d.at(s3d.ellipse(390, 570), y=-20, z=310),
                        s3d.at(s3d.ellipse(440, 640), y=-20, z=390))
        bowl = s3d.material(bowl, *CERAMIC)
        cavity = s3d.loft("vintage_deep_basin_cavity",
                          s3d.at(s3d.ellipse(180, 240), y=-45, z=240),
                          s3d.at(s3d.ellipse(300, 430), y=-45, z=320),
                          s3d.at(s3d.ellipse(360, 520), y=-35, z=410))
        s3d.cut(bowl, cavity)
        parts.append(bowl)
        parts.append(s3d.at(s3d.material(s3d.extrude("trap_water", s3d.ellipse(180, 230), 10), *WATER),
                            y=-45, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vertical_brass_flush_pipe", 36, 1220), *BRASS),
                            y=220, z=400))
        seat = s3d.at(s3d.material(s3d.extrude("oak_ring_seat", s3d.ellipse(440, 630), 20), *OAK),
                      y=-20, z=390)
        s3d.cut(seat, s3d.at(s3d.extrude("oak_seat_opening", s3d.ellipse(320, 480), 30),
                             y=-40, z=385))
        lid = s3d.at(s3d.material(s3d.extrude("solid_oak_lid", s3d.ellipse(430, 620), 20), *OAK),
                     y=-20, z=410)
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_pull_handle", 42, 30), *CERAMIC),
                            x=170, y=110, z=1240))
        parts.append(s3d.material(s3d.wire("hanging_brass_flush_arm", [
            (170, 150, 1750), (170, 110, 1750), (170, 110, 1270)], 12), *BRASS))
    tank = s3d.at(s3d.material(s3d.box("oak_clad_high_wall_tank", 480, 220, 350), *OAK),
                  y=230, z=1620)
    s3d.shell(tank, 20, open="+Z")
    parts.append(tank)
    parts.append(s3d.at(s3d.material(s3d.box("oak_tank_cap", 480, 220, 10), *OAK),
                        y=230, z=1970))
    s3d.joint("seat_hinge", seat, on=s3d.bbox(bowl, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(bowl, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 98))
    return s3d.assembly("toilet_vintage_high_tank", *parts, seat, lid)
