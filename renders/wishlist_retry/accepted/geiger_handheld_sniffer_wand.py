"""Pistol-grip handheld radiation sniffer wand with LCD collar and perforated probe nose."""
import sand3d as s3d

PLASTIC = ("plastic", "#2A2D32")
GOLD = ("painted_metal", "#C89A28")
LCD = ("plastic", "#1E2824")
STEEL = ("brushed_steel", "#A2A8AE")


def build():
    parts = []
    # Pistol grip seated at z=0
    grip = s3d.at(s3d.material(s3d.box("ergonomic_handle", 32, 42, 115), *PLASTIC), x=-120, z=0)
    parts.append(grip)

    # Gold battery barrel + LCD readout collar
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("battery_barrel", 48, 125), *GOLD), x=-105, z=100, ry=90)
        collar = s3d.at(s3d.material(s3d.cylinder("lcd_collar", 56, 42), *LCD), x=20, z=100, ry=90)
        probe = s3d.at(s3d.material(s3d.cylinder("probe_nose", 36, 180), *STEEL), x=62, z=100, ry=90)
        parts.extend([barrel, collar, probe])

    return s3d.assembly("geiger_handheld_sniffer_wand", *parts)
