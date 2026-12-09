"""Romantic champagne service tray with copper ice bucket, chilled bottle, and two flutes."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
COPPER = ("copper", "#C46D3B")
GLASS = ("glass", "#E2F2F6")
BOTTLE = ("glass", "#1E3824")
FOIL = ("painted_metal", "#D4AF37")


def build():
    parts = []
    # Mirrored chrome tray (420 x 320 x 24)
    tray = s3d.at(s3d.material(s3d.box("chrome_tray", 420, 320, 24), *CHROME), z=0)
    parts.append(tray)

    with s3d.facets(10):
        # Copper ice bucket (d=220, h=220) seated on tray at z=24
        bucket_outer = s3d.at(s3d.material(s3d.cylinder("copper_ice_bucket", 220, 220), *COPPER), x=-80, y=20, z=24)
        bucket_cut = s3d.at(s3d.cylinder("bucket_cavity", 184, 200), x=-80, y=20, z=44)
        bucket = s3d.cut(bucket_outer, bucket_cut)
        parts.append(bucket)

        # Chilled champagne bottle lying on its side (len=320, d=88)
        with s3d.facets(8):
            bottle = s3d.at(s3d.material(s3d.cylinder("chilled_bottle", 88, 240), *BOTTLE), x=110, y=-140, z=68, ry=90)
            foil = s3d.at(s3d.material(s3d.cylinder("bottle_foil", 44, 80), *FOIL), x=170, y=-140, z=68, ry=90)
            parts.extend([bottle, foil])

        # Two slender champagne flutes (d=64, h=220)
        for idx, fx in enumerate((100, 170)):
            stem = s3d.at(s3d.material(s3d.cylinder(f"flute_stem_{idx}", 12, 120), *GLASS), x=fx, y=90, z=24)
            bowl = s3d.at(s3d.material(s3d.cone(f"flute_bowl_{idx}", 24, 100, d2=64), *GLASS), x=fx, y=90, z=144)
            parts.extend([stem, bowl])

    return s3d.assembly("sd_champagne_bucket_copper_two_flute_tray", *parts)
