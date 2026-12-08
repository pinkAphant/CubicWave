"""Stylized wedding tuxedo valet stand with tripod pedestal, jacket shoulders, bow tie, and chrome tray."""
import sand3d as s3d

WALNUT = ("walnut", "#3A241A")
FABRIC = ("fabric", "#1E2024")
BOWTIE = ("fabric", "#9E1628")
CHROME = ("chrome", "#CFD8E0")
GLASS = ("glass", "#E8F4FA")


def build():
    parts = []
    with s3d.facets(8):
        # Walnut tripod pedestal (460 x 460 x 1040)
        for lx, ly in ((-190, -190), (190, -190), (0, 220)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{lx}_{ly}", 36, 1040), *WALNUT), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_hub", 120, 60), *WALNUT), z=1020))

        # Tailored tuxedo jacket shoulders (z=1080..1280)
        parts.append(s3d.at(s3d.material(s3d.box("tuxedo_shoulders", 420, 140, 120), *FABRIC), z=1080))
        parts.append(s3d.at(s3d.material(s3d.box("lapel_left", 60, 24, 110), *FABRIC), x=-70, y=-76, z=1090))
        parts.append(s3d.at(s3d.material(s3d.box("lapel_right", 60, 24, 110), *FABRIC), x=70, y=-76, z=1090))
        parts.append(s3d.at(s3d.material(s3d.box("bow_tie", 90, 24, 44), *BOWTIE), y=-80, z=1160))

        # Extended chrome tray holding two flutes (reaches x=+230 -> total width 460 mm)
        parts.append(s3d.at(s3d.material(s3d.box("chrome_tray", 260, 180, 16), *CHROME), x=100, z=1040))
        for fx in (40, 160):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_stem_{fx}", 12, 120), *GLASS), x=fx, z=1056))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flute_bowl_{fx}", 24, 100, d2=56), *GLASS), x=fx, z=1176))

    return s3d.assembly("sd_champagne_tower_tuxedo_valet_butler", *parts)
