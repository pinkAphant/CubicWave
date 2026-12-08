import sand3d as s3d

W, D, H = 195, 115, 95
WHITE = ("ceramic", "#faf7f2")
BUTTER = ("plastic", "#facc15")
CORN = ("ceramic", "#eab308")
HUSK = ("ceramic", "#a3b18a")


def build():
    tray = s3d.shell(s3d.chamfer(s3d.box("elongated_open_butter_tray", W, D, 20), 5), 10, open="+Z")
    tray = s3d.at(s3d.material(tray, *WHITE), z=0)
    butter = s3d.at(s3d.material(s3d.chamfer(s3d.box("golden_butter_stick", 120, 44, 22), 3), *BUTTER), z=10)
    with s3d.facets(8):
        cob_profile = s3d.poly([(0, 0), (20, 0), (32, 22), (35, 90), (27, 132), (0, 160)])
        cob = s3d.at(s3d.material(s3d.revolve("sculpted_corn_cob_lid", cob_profile), *CORN), x=-80, z=56, ry=90)
        husk_parts = []
        for sy, tag in ((-1, "front"), (1, "back")):
            profile = s3d.poly([(-80, 0), (-48, 14), (25, 30), (80, 12), (40, 0)])
            husk = s3d.extrude(f"curved_husk_{tag}", profile, 10)
            husk_parts.append(s3d.at(s3d.material(husk, *HUSK), y=sy * 28, z=38, rx=90))
    lid = s3d.group("corn_cob_lid_lift_group", cob, *husk_parts)
    s3d.joint("lid_lift", lid, on=s3d.bbox(tray, "+Z"), kind="prismatic", axis="Z", range=(0, 80))
    return s3d.assembly("thx_butter_dish_corn_cob", tray, butter, lid)
