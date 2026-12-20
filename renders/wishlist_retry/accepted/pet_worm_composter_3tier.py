"""Three-tier stacking vermicompost worm farm bin with spigot."""
import sand3d as s3d

DARK = ("plastic", "#23262C")
TRAY = ("plastic", "#2E5B4E")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    with s3d.facets(8):
        for lx in (-180, 180):
            for ly in (-180, 180):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 32, 120), *DARK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_pipe", 24, 60), *BRASS), x=0, y=-190, z=120, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("tray_1", 440, 440, 160), *TRAY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("tray_2", 440, 440, 160), *TRAY), z=280))
    parts.append(s3d.at(s3d.material(s3d.box("tray_3", 440, 440, 160), *TRAY), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("top_lid", 440, 440, 40), *DARK), z=600))

    return s3d.assembly("pet_worm_composter_3tier", *parts)
