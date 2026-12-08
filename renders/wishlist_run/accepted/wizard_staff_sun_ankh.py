"""Solar Ankh Scepter Staff 240x120x1750 mm seated at z=0: white marble and brass banded shaft crowned by golden sun-disc and solar loop."""
import sand3d as s3d

MARBLE = ("marble", "#E6E2D8")
BRASS = ("brass", "#E2B44C")
SOLAR = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(10):
        # Flared marble base seated at z=0
        base = s3d.at(s3d.material(s3d.cone("staff_base", 120, 140, d2=64), *MARBLE), z=0)
        parts.append(base)

        # Main shaft (z=140..1420)
        shaft = s3d.at(s3d.material(s3d.cylinder("staff_shaft", 44, 1280), *MARBLE), z=140)
        parts.append(shaft)

        # Brass grip bands
        for i, bz in enumerate((320, 680, 1040)):
            band = s3d.at(s3d.material(s3d.cylinder(f"shaft_band_{i}", 56, 36), *BRASS), z=bz)
            parts.append(band)

        # Crossbar collar (240 mm wide)
        crossbar = s3d.at(s3d.material(s3d.box("ankh_crossbar", 240, 36, 36), *BRASS), z=1380)
        parts.append(crossbar)

        # Golden sun-disc + glowing solar loop crown (top at z=1750)
        disc = s3d.at(s3d.material(s3d.cylinder("sun_disc", 150, 28), *BRASS), z=1520, rx=90)
        parts.append(disc)
        loop = s3d.at(s3d.material(s3d.torus("solar_loop", 140, 24), *SOLAR), z=1606)
        parts.append(loop)

    return s3d.assembly("wizard_staff_sun_ankh", *parts)
