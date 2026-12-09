"""Self-serve car-wash selector panel and wand stand seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("painted_metal", "#22262C")
RED = ("plastic", "#C82824")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    # Brushed steel coin meter box (240 x 180 x 420 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("meter_box", 240, 180, 420), *STEEL), x=-120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("meter_face", 200, 20, 220), *DARK), x=-120, y=-94, z=140))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotary_dial", 96, 44), *RED), x=-120, y=-96, z=250, rx=90))
        # Adjacent wand holster tube (120 x 120 x 1520)
        parts.append(s3d.at(s3d.material(s3d.tube("wand_holster", 110, 86, 1520), *STEEL), x=185, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("holster_base", 120, 24), *DARK), x=185, z=0))
        # Chrome wash wand resting in holster
        parts.append(s3d.at(s3d.material(s3d.cylinder("wash_wand", 28, 680), *CHROME), x=185, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("wand_grip", 44, 44, 160), *DARK), x=185, z=900))
    asm = s3d.assembly("station_carwash_wand_bay", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
