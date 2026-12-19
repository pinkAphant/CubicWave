"""Slim cylindrical aluminium vape pen with brass 510 collar, glass tank window, and tapered mouthpiece."""
import sand3d as s3d

ALU = ("aluminium", "#2a2e35")
BRASS = ("brass", "#c9a24b")
GLASS = ("glass", "#d8eef5")
PLASTIC = ("plastic", "#1e2024")


def build():
    with s3d.facets(12):
        # Lower aluminium battery tube (z=0..72)
        battery = s3d.at(
            s3d.material(s3d.cylinder("pen_battery", 16, 72), *ALU),
            z=0,
        )
        # Brass 510 collar (z=72..82)
        collar = s3d.at(
            s3d.material(s3d.cylinder("pen_collar", 18, 10), *BRASS),
            z=72,
        )
        # Glass tank window (z=82..102)
        tank = s3d.at(
            s3d.material(s3d.cylinder("pen_tank", 16, 20), *GLASS),
            z=82,
        )
        # Tapered black plastic mouthpiece (z=102..125)
        mouthpiece = s3d.at(
            s3d.material(s3d.cone("pen_mouthpiece", 16, 23, d2=10), *PLASTIC),
            z=102,
        )

    return s3d.assembly("vape_pen_slim_stick", battery, collar, tank, mouthpiece)
