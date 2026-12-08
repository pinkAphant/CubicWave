"""Countertop `brushed_steel` (#808890) slotted bar drip tray seated at z=0 with removable perforated top drain grate."""
import sand3d as s3d

STEEL = ("brushed_steel", "#808890")


def build():
    parts = []
    # Countertop drip tray basin (420 x 160 x 26)
    basin = s3d.at(s3d.material(s3d.box("drip_basin", 420, 160, 26), *STEEL), z=0)
    parts.append(basin)
    # Removable perforated top drain grate
    grate = s3d.at(s3d.material(s3d.box("drain_grate", 400, 140, 10), *STEEL), z=16)
    parts.append(grate)
    return s3d.assembly("bar_drip_tray_counter", *parts)
