"""Pistol-grip handheld radiation sniffer wand with LCD collar and probe nose."""
import sand3d as s3d

PLASTIC = ("plastic", "#2A2D32")
GOLD = ("painted_metal", "#C89A28")
LCD = ("light", "#78E878")
STEEL = ("brushed_steel", "#A2A8AE")


def build():
    parts = []
    # Pistol grip seated at z=0
    grip = s3d.at(s3d.material(s3d.box("ergonomic_handle", 34, 42, 118), *PLASTIC), y=110, z=0)
    parts.append(grip)

    # Main body housing + LCD readout collar
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("main_housing", 56, 145), *PLASTIC), y=125, z=108, rx=90)
        lcd_collar = s3d.at(s3d.material(s3d.cylinder("lcd_readout_collar", 62, 34), *GOLD), y=10, z=108, rx=90)
        lcd_screen = s3d.at(s3d.material(s3d.box("lcd_screen", 36, 12, 24), *LCD), y=-18, z=96)
        battery_barrel = s3d.at(s3d.material(s3d.cylinder("battery_barrel", 44, 115), *GOLD), y=125, z=108, rx=90)
        probe_nose = s3d.at(s3d.material(s3d.cylinder("perforated_probe_nose", 28, 180), *STEEL), y=-155, z=108, rx=90)
        probe_tip = s3d.at(s3d.material(s3d.cone("probe_tip", 28, 24, d2=8), *STEEL), y=-335, z=108, rx=90)
    parts.extend([body, lcd_collar, lcd_screen, battery_barrel, probe_nose, probe_tip])

    return s3d.assembly("geiger_handheld_sniffer_wand", *parts)
