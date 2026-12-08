"""Pastel ceramic rain-boot umbrella stand with two furled spring umbrellas."""
import sand3d as s3d

CERAMIC = ("ceramic", "#fde047")
PINK = ("velvet", "#f472b6")
BLUE = ("velvet", "#38bdf8")
BRASS = ("brass", "#d8a84e")


def build():
    parts = []
    with s3d.facets(8):
        # Hollow ceramic rain boot seated at z=0
        boot_outer = s3d.at(
            s3d.material(s3d.cylinder("rain_boot_outer", 220, 340), *CERAMIC),
            x=0,
            y=0,
            z=0,
        )
        boot_cav = s3d.at(
            s3d.cylinder("rain_boot_cavity", 170, 300),
            x=0,
            y=0,
            z=50,
        )
        boot = s3d.cut(boot_outer, boot_cav)
        parts.append(boot)

        # Two furled spring umbrellas seated inside boot cavity at z=50
        for name, mat, ux, uy, uh, tilt in [
            ("pink_umbrella", PINK, -32, 18, 460, -8),
            ("blue_umbrella", BLUE, 34, -20, 420, 8),
        ]:
            shaft = s3d.at(
                s3d.material(s3d.cylinder(f"{name}_shaft", 16, uh), *BRASS),
                x=ux,
                y=uy,
                z=50,
                ry=tilt,
            )
            canopy = s3d.at(
                s3d.material(s3d.cone(f"{name}_furled_canopy", 48, 140, d2=18), *mat),
                x=ux + tilt * 2,
                y=uy,
                z=50 + uh - 140,
            )
            parts.extend([shaft, canopy])

    return s3d.assembly("easter_umbrella_floral_stand", *parts)
