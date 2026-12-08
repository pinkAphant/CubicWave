import sand3d as s3d

BASE_W, BASE_H, POLE_D, POLE_H = 280, 30, 44, 1600
OAK = ("oak", "#5c3a21")
ALUMINIUM = ("aluminium", "#dce2e8")


def build():
    foot_x = s3d.at(s3d.material(s3d.chamfer(s3d.box("heavy_cross_base_x", BASE_W, 72, BASE_H), 8), *OAK), z=0)
    foot_y = s3d.at(s3d.material(s3d.chamfer(s3d.box("heavy_cross_base_y", 72, BASE_W, BASE_H), 8), *OAK), z=0)
    socket = s3d.at(s3d.material(s3d.box("pole_socket", 66, 66, 10), *OAK), z=30)
    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cylinder("unadorned_aluminum_pole", POLE_D, POLE_H), *ALUMINIUM), z=40)
        cap = s3d.at(s3d.material(s3d.cylinder("flat_top_cap", POLE_D, 10), *ALUMINIUM), z=1640)
    return s3d.assembly("xmas_festivus_aluminum_pole", foot_x, foot_y, socket, pole, cap)
