import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 320, 110, 42
VELVET = ("velvet", "#faf7f2")
CHROME = ("chrome", "#dce2e8")
CRYSTAL = ("glass", "#e6f4f8")


def build():
    parts = []
    box = s3d.shell(s3d.box("open_presentation_box", 320, 110, 42), 8, open="+Z")
    parts.append(s3d.material(box, *VELVET))
    parts.append(s3d.at(s3d.material(s3d.box("satin_fitted_liner", 300, 90, 10), *VELVET), z=8))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("knife_crystal_handle", 22, 82), *CRYSTAL), x=-142, y=-25, z=20, ry=90))
        knife_profile = s3d.poly([(-55, -10), (58, -10), (76, 0), (55, 10), (42, 5), (32, 10), (22, 5), (12, 10), (2, 5), (-8, 10), (-18, 5), (-28, 10), (-38, 5), (-55, 8)])
        parts.append(s3d.at(s3d.material(s3d.extrude("serrated_cake_knife_blade", knife_profile, 10), *CHROME), x=-5, y=-25, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("server_crystal_handle", 24, 76), *CRYSTAL), x=-140, y=27, z=20, ry=90))
        server_profile = s3d.poly([(-50, -7), (-18, -7), (65, -32), (65, 32), (-18, 7), (-50, 7)])
        parts.append(s3d.at(s3d.material(s3d.extrude("triangular_pie_server", server_profile, 10), *CHROME), x=-5, y=27, z=20))
        parts.append(s3d.at(s3d.material(s3d.box("knife_handle_ferrule", 12, 26, 22), *CHROME), x=-64, y=-25, z=18))
    return s3d.assembly("party_cake_knife_server_box", *parts)
