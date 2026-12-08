"""Roadside environmental radiation monitoring pole with NEMA box, solar panel, and sensor tube."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
NEMA = ("painted_metal", "#C6C2B6")
GLASS = ("glass", "#1E324A")
PLASTIC = ("plastic", "#DCD8CC")


def build():
    parts = []
    # Flanged pipe mast seated at z=0
    flange = s3d.at(s3d.material(s3d.box("mast_flange", 220, 220, 24), *STEEL), z=0)
    mast = s3d.at(s3d.material(s3d.box("steel_mast", 76, 76, 1626), *STEEL), z=24)
    parts.extend([flange, mast])

    # NEMA enclosure box mounted on mast
    nema_box = s3d.at(s3d.material(s3d.box("nema_enclosure", 280, 180, 360), *NEMA), y=-110, z=1080)
    parts.append(nema_box)

    # Side glass solar panel
    solar_frame = s3d.at(s3d.material(s3d.box("solar_frame", 220, 24, 320), *STEEL), x=150, y=20, z=1140, ry=18)
    solar_glass = s3d.at(s3d.material(s3d.box("solar_panel", 200, 12, 290), *GLASS), x=150, y=10, z=1155, ry=18)
    parts.extend([solar_frame, solar_glass])

    # Vertical plastic sensor tube
    with s3d.facets(12):
        sensor_tube = s3d.at(s3d.material(s3d.cylinder("sensor_tube", 64, 420), *PLASTIC), x=-188, z=1080)
        parts.append(sensor_tube)

    return s3d.assembly("geiger_weatherproof_station", *parts)
