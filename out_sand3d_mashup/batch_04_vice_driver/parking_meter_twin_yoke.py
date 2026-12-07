"""Twin-head Y-yoke double-space street parking meter (480x180x1360mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#7D858D")
ACCENT = ("painted_metal", "#E63946")
METAL = ("aluminium", "#D4DCE2")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Y-yoke crossbar and twin mechanical meter heads
    parts.append(s3d.at(s3d.material(s3d.box("yoke_bar_3", 360, 76, 68), *STEEL), z=980))
    parts.append(s3d.at(s3d.material(s3d.box("head_low_4", 140, 120, 180), *BODY), x=-160, z=1048))
    parts.append(s3d.at(s3d.material(s3d.dome("head_dome_5", 150, 130), *BODY), x=-160, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("window_6", 90, 134, 86), *GLASS), x=-160, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("flag_7", 54, 18, 44), *LIGHT), x=-160, y=-54, z=1250))
    parts.append(s3d.at(s3d.material(s3d.box("head_low_8", 140, 120, 180), *BODY), x=160, z=1048))
    parts.append(s3d.at(s3d.material(s3d.dome("head_dome_9", 150, 130), *BODY), x=160, z=1228))
    parts.append(s3d.at(s3d.material(s3d.box("window_10", 90, 134, 86), *GLASS), x=160, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("flag_11", 54, 18, 44), *LIGHT), x=160, y=-54, z=1250))
    return s3d.assembly("parking_meter_twin_yoke", *parts)
