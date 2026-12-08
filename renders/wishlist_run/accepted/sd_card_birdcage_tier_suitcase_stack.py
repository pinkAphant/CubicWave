"""Vintage stacked wedding-card suitcases with brass clasps and pink ribbon banner."""
import sand3d as s3d

LEATHER_CREAM = ("leather", "#EAE2D4")
LEATHER_TAN = ("leather", "#C89878")
BRASS = ("brass", "#C99A3B")
RIBBON_PINK = ("fabric", "#E89EB4")


def build():
    parts = []
    # Lower leather case (440 x 320 x 150 at z=0)
    lower_case = s3d.at(s3d.material(s3d.box("lower_suitcase", 440, 320, 150), *LEATHER_CREAM), z=0)
    parts.append(lower_case)

    # Upper leather case (380 x 270 x 130 at z=150)
    upper_case = s3d.at(s3d.material(s3d.box("upper_suitcase", 380, 270, 130), *LEATHER_TAN), z=150)
    parts.append(upper_case)

    # Brass clasps on lower case front (-Y) and upper case front
    for cx in (-140, 140):
        parts.append(s3d.at(s3d.material(s3d.box(f"lower_clasp_{cx}", 28, 16, 44), *BRASS), x=cx, y=-160, z=110))
    for cx in (-120, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"upper_clasp_{cx}", 28, 16, 44), *BRASS), x=cx, y=-135, z=220))

    # Pink fabric ribbon banner draped across upper case
    ribbon = s3d.at(s3d.material(s3d.box("ribbon_banner", 390, 280, 16), *RIBBON_PINK), z=264)
    parts.append(ribbon)

    return s3d.assembly("sd_card_birdcage_tier_suitcase_stack", *parts)
