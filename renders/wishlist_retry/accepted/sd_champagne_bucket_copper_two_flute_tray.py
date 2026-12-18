"""Romantic champagne service tray with copper ice bucket, bottle, and flutes."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
COPPER = ("copper", "#C46D3B")
GLASS = ("glass", "#E2F2F6")
BOTTLE = ("glass", "#1E3824")
FOIL = ("copper", "#C46D3B")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("mirror_chrome_tray", 420, 320, 24), *CHROME), z=0)
    parts.append(tray)

    with s3d.facets(10):
        bucket = s3d.at(s3d.material(s3d.cylinder("copper_ice_bucket", 170, 160), *COPPER), x=-90, y=20, z=24)
        parts.append(bucket)
        bottle = s3d.at(s3d.material(s3d.cylinder("champagne_bottle_body", 84, 210), *BOTTLE), x=40, y=20, z=24)
        neck = s3d.at(s3d.material(s3d.cone("champagne_bottle_neck", 84, 106, d2=28), *BOTTLE), x=40, y=20, z=234)
        foil = s3d.at(s3d.material(s3d.cylinder("bottle_foil_cap", 32, 44), *FOIL), x=40, y=20, z=300)
        parts.extend([bottle, neck, foil])

        for i, fx in enumerate((115, 170)):
            base = s3d.at(s3d.material(s3d.cylinder(f"flute_base_{i}", 56, 10), *GLASS), x=fx, y=-60, z=24)
            stem = s3d.at(s3d.material(s3d.cylinder(f"flute_stem_{i}", 12, 140), *GLASS), x=fx, y=-60, z=34)
            bowl = s3d.at(s3d.material(s3d.cone(f"flute_bowl_{i}", 24, 180, d2=48), *GLASS), x=fx, y=-60, z=174)
            parts.extend([base, stem, bowl])

    return s3d.assembly("sd_champagne_bucket_copper_two_flute_tray", *parts)
