import sand3d as s3d

WIDTH = 285
DEPTH = 58
HEIGHT = 32
BODY_H = 24


def build():
    body = s3d.material(s3d.box("surge_protector_shell", WIDTH, DEPTH, BODY_H), "plastic", color="#E4E6EA")
    centers = (-115, -77, -39, -1, 37, 75)
    cutters = [s3d.at(s3d.box(f"socket_recess_cutter_{i + 1}", 30, 38, 8), x=x, z=16) for i, x in enumerate(centers)]
    body = s3d.at(s3d.cut(body, *cutters), z=0)
    rocker = s3d.at(s3d.material(s3d.box("illuminated_rocker_switch", 20, 20, 8), "light", color="#FF4824"), x=125, y=-13, z=24)
    with s3d.facets(8):
        cord = s3d.at(s3d.material(s3d.tube("coiled_rubber_cord_stub", 22, 12, 10), "rubber", color="#2C3036"), x=125, y=15, z=22)
    return s3d.assembly("surge_strip_6outlet", body, rocker, cord)
