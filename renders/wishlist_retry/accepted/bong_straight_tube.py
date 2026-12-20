"""Classic straight-tube glass water pipe seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
DOWNSTEM = ("glass", "#a8dce8")
BOWL = ("ceramic", "#38a8b8")


def build():
    with s3d.facets(12):
        # Flared circular foot (120 mm dia, 16 mm tall)
        foot = s3d.at(s3d.material(s3d.cylinder("flared_foot", 120, 16), *GLASS), z=0)

        # Main straight tube (64 mm dia, 280 mm tall)
        tube = s3d.at(s3d.material(s3d.cylinder("main_tube", 64, 280), *GLASS), z=16)

        # Ice-pinch ring (76 mm dia, 16 mm tall)
        pinch = s3d.at(s3d.material(s3d.cylinder("ice_pinch_ring", 76, 16), *GLASS), z=160)

        # Angled glass downstem (24 mm dia)
        downstem = s3d.at(
            s3d.material(s3d.cylinder("glass_downstem", 24, 110), *DOWNSTEM),
            x=-20, z=12, ry=-35,
        )

        # Ceramic bowl (44 mm dia, 36 mm tall)
        bowl = s3d.at(
            s3d.material(s3d.cylinder("ceramic_bowl", 44, 36), *BOWL),
            x=-52, z=68,
        )

    return s3d.assembly("bong_straight_tube", foot, tube, pinch, downstem, bowl)
