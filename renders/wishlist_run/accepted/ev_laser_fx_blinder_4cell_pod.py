"""2x2 array of parabolic crowd-blinder reflectors on a T-stand."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
FRAME = ("steel", "#3C4248")
LIGHT = ("light", "#FFDC90")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plate", 320, 40), *FRAME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 72, 1260), *FRAME), z=40))
        parts.append(s3d.at(s3d.material(s3d.box("crossbar", 720, 60, 60), *FRAME), z=1300))
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cone(f"reflector_{sx}_{sy}", 120, 110, d2=240), *STEEL), x=sx * 180, y=sy * 100, z=1360))
                parts.append(s3d.at(s3d.material(s3d.sphere(f"halogen_{sx}_{sy}", 90), *LIGHT), x=sx * 180, y=sy * 100, z=1470))
    return s3d.assembly("ev_laser_fx_blinder_4cell_pod", *parts)
