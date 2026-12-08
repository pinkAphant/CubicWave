"""Sleek painted_metal oil cartridge pen with ceramic mouthpiece."""
import sand3d as s3d

PAINTED = ("painted_metal", "#1F2328")
CERAMIC = ("ceramic", "#F0ECE2")
GLASS = ("glass", "#E2F2F6")
BRASS = ("brass", "#C49A3E")


def build():
    with s3d.facets(12):
        # Painted metal battery body (z=0..76)
        battery = s3d.at(
            s3d.material(s3d.cylinder("pen_battery_body", 16, 76), *PAINTED),
            z=0,
        )
        # Brass center post collar (z=76..84)
        collar = s3d.at(
            s3d.material(s3d.cylinder("brass_center_post", 12, 8), *BRASS),
            z=76,
        )
        # Glass oil chamber (z=84..112)
        chamber = s3d.at(
            s3d.material(s3d.cylinder("glass_oil_chamber", 14, 28), *GLASS),
            z=84,
        )
        # Flared ceramic white mouthpiece (z=112..130)
        mouthpiece = s3d.at(
            s3d.material(s3d.cone("ceramic_mouthpiece", 14, 18, d2=19), *CERAMIC),
            z=112,
        )

    return s3d.assembly("vape_pen_ceramic_tip", battery, collar, chamber, mouthpiece)
