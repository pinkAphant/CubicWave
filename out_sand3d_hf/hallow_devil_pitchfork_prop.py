import sand3d as s3d

HEIGHT = 1350
HEAD_WIDTH = 190
POLE = ("plastic", "#1e2226")
CRIMSON = ("painted_metal", "#dc2626")


def build():
    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cone("tapered_devil_pole", 44, 1130, d2=24), *POLE), z=0)
        socket = s3d.at(s3d.material(s3d.cylinder("crimson_head_socket", 44, 70), *CRIMSON), z=1130)
        shoulder = s3d.material(s3d.wire("curved_trident_shoulders", [(-78, 0, 1220), (-72, 0, 1180), (0, 0, 1170), (72, 0, 1180), (78, 0, 1220)], 20), *CRIMSON)
        center = s3d.at(s3d.material(s3d.cone("center_spear_tine", 28, 160, d2=10), *CRIMSON), z=1190)
        left = s3d.at(s3d.material(s3d.cone("left_barbed_tine", 24, 125, d2=10), *CRIMSON), x=-78, z=1220)
        right = s3d.at(s3d.material(s3d.cone("right_barbed_tine", 24, 125, d2=10), *CRIMSON), x=78, z=1220)
        barbs = []
        for side in (-1, 1):
            barbs.append(s3d.at(s3d.material(s3d.cone(f"side_barb_{side}", 20, 55, d2=10), *CRIMSON), x=side * 85, z=1235))
    return s3d.assembly("hallow_devil_pitchfork_prop", pole, socket, shoulder, center, left, right, *barbs)
