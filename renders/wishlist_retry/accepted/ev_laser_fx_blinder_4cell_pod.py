"""Stylized low-poly 2x2 crowd-blinder laser FX pod on a T-stand."""
import sand3d as s3d

STEEL = ("steel", "#282c32")
FRAME = ("steel", "#3c4248")
LIGHT = ("light", "#ffdc90")


def build():
    parts = []

    # Steel T-stand seated at z=0 (720 x 380 x 1750 mm)
    foot = s3d.at(
        s3d.material(s3d.box("stand_foot", 720, 380, 44), *FRAME),
        z=0,
    )
    mast = s3d.at(
        s3d.material(s3d.box("stand_mast", 80, 80, 1320), *FRAME),
        z=44,
    )
    crossbar = s3d.at(
        s3d.material(s3d.box("stand_crossbar", 680, 64, 64), *FRAME),
        z=1364,
    )
    parts.extend([foot, mast, crossbar])

    # 2x2 array of parabolic crowd-blinder reflectors with light pods
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx = sx * 170
                cy = sy * 95
                cz = 1428
                reflector = s3d.at(
                    s3d.material(s3d.cone(f"blinder_reflector_{sx}_{sy}", 140, 180, d2=64), *STEEL),
                    x=cx,
                    y=cy,
                    z=cz,
                )
                pod = s3d.at(
                    s3d.material(s3d.sphere(f"halogen_pod_{sx}_{sy}", 110), *LIGHT),
                    x=cx,
                    y=cy,
                    z=cz + 110,
                )
                parts.extend([reflector, pod])

    return s3d.assembly("ev_laser_fx_blinder_4cell_pod", *parts)
