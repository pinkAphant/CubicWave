"""Tropical thatched palapa beach umbrella with oak pole and sand collar."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
PINE_COLLAR = ("pine", "#C8A258")
THATCH = ("pine", "#D2AA54")
THATCH_DARK = ("pine", "#B88E3C")


def build():
    parts = []
    with s3d.facets(12):
        # Sand-table collar seated at z=0
        collar = s3d.at(
            s3d.material(s3d.cylinder("sand_collar", 420, 120), *PINE_COLLAR),
            z=0,
        )
        # Oak bamboo-look pole
        pole = s3d.at(
            s3d.material(s3d.cylinder("oak_pole", 96, 2040), *OAK),
            z=120,
        )
        parts.extend([collar, pole])

    # Layered conical thatch roof (z=1960..2280)
    thatch_lower = s3d.at(
        s3d.material(s3d.cone("thatch_lower", 1850, 180, d2=1100), *THATCH_DARK),
        z=1960,
    )
    thatch_upper = s3d.at(
        s3d.material(s3d.cone("thatch_upper", 1180, 160, d2=120), *THATCH),
        z=2120,
    )
    parts.extend([thatch_lower, thatch_upper])

    return s3d.assembly("sd_beach_umbrella_tiki_thatch_palapa", *parts)
