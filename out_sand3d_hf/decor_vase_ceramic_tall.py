"""Sculptural cobalt-blue glazed ceramic amphora table vase."""
import sand3d as s3d

COBALT = ("ceramic", "#26548C")


def build():
    # 16-gon amphora profile (196 mm dia x 360 mm, hollowed >=12 mm thick, <=340 tris)
    profile = s3d.poly([
        (0, 0),
        (54, 0),
        (98, 145),
        (38, 290),
        (52, 360),
        (38, 360),
        (24, 290),
        (78, 145),
        (40, 20),
        (0, 20),
    ])
    with s3d.facets(16):
        amphora = s3d.at(
            s3d.material(s3d.revolve("amphora_body", profile, angle=360), *COBALT),
            z=0,
        )

    # Twin curved stub ceramic loop handles spanning z=210..296
    h_pts = [
        (44, 0),
        (86, 12),
        (92, 50),
        (76, 86),
        (36, 86),
        (36, 70),
        (68, 70),
        (76, 48),
        (70, 24),
        (44, 16),
    ]
    handle_r = s3d.at(
        s3d.material(s3d.extrude("handle_right", s3d.poly(h_pts), 16), *COBALT),
        rx=90,
    )
    handle_r = s3d.at(handle_r, y=0, z=210)

    h_pts_l = [(-x, z) for (x, z) in reversed(h_pts)]
    handle_l = s3d.at(
        s3d.material(s3d.extrude("handle_left", s3d.poly(h_pts_l), 16), *COBALT),
        rx=90,
    )
    handle_l = s3d.at(handle_l, y=0, z=210)

    return s3d.assembly("decor_vase_ceramic_tall", amphora, handle_r, handle_l)
