import sand3d as s3d

WIDTH = 156
HEIGHT = 188
GLASS = ("glass", "#E6F2F5")


def build():
    with s3d.facets(12):
        foot_profile = [(0, 0), (65, 0), (78, 12), (58, 20), (38, 24), (25, 34), (20, 58), (26, 70), (0, 70)]
        pedestal = s3d.material(s3d.revolve("scalloped_crystal_pedestal_foot", s3d.poly(foot_profile)), *GLASS)
        bowl_profile = [(0, 0), (22, 0), (42, 10), (62, 30), (78, 62), (78, 72), (66, 72), (51, 35), (0, 14)]
        bowl = s3d.at(s3d.material(s3d.revolve("faceted_diamond_cut_open_bowl", s3d.poly(bowl_profile)), *GLASS), z=68)
        lid_profile = [(0, 0), (76, 0), (78, 6), (43, 26), (12, 38), (7, 50), (4, 58), (0, 48)]
        lid = s3d.at(s3d.material(s3d.revolve("domed_spire_finial_lid", s3d.poly(lid_profile)), *GLASS), z=130)
    lid_group = s3d.group("candy_lid_lift_group", lid)
    s3d.joint("candy_lid_lift", lid_group, on=s3d.bbox(bowl, "+Z"), kind="prismatic", axis="Z", range=(0, 90))
    return s3d.assembly("candy_dish_footed_pedestal", pedestal, bowl, lid_group)
