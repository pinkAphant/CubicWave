"""Lithe blunt-faceted tuxedo alley cat mid-stride at z=0."""
import sand3d as s3d

VELVET_BLK = ("velvet", "#1E2024")
PAW_WHITE = ("fabric", "#F0EFE8")
EYE_GREEN = ("glossy_plastic", "#38B84A")
NOSE_PINK = ("plastic", "#E57A8C")


def build():
    parts = []
    # Four slender tapered black velvet legs with white paw socks at z=0
    with s3d.facets(6):
        legs = [(-44, -120, -10), (44, -100, 12), (-44, 120, 10), (44, 100, -12)]
        for idx, (lx, ly, ang) in enumerate(legs, 1):
            paw = s3d.material(s3d.cylinder(f"paw_sock_{idx}", 42, 36), *PAW_WHITE)
            leg = s3d.material(s3d.cone(f"cat_leg_{idx}", 38, 160, d2=50), *VELVET_BLK)
            parts.append(s3d.at(paw, x=lx, y=ly, z=0))
            parts.append(s3d.at(leg, x=lx, y=ly, z=32, rx=ang))

    # Sleek black velvet torso (y=-145..+165, z=146..242)
    parts.append(s3d.at(s3d.material(s3d.box("cat_torso", 110, 310, 96), *VELVET_BLK), y=10, z=146))

    # Long curved question-mark tail rising cleanly to z=380 (spanning Y=-341..+276 = 617 mm)
    parts.append(s3d.at(s3d.material(s3d.box("tail_base", 34, 190, 34), *VELVET_BLK), y=-220, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("tail_mid", 30, 34, 130), *VELVET_BLK), y=-290, z=236))
    parts.append(s3d.at(s3d.material(s3d.box("tail_tip", 26, 66, 26), *VELVET_BLK), y=-308, z=354))

    # White fabric chest bib
    parts.append(s3d.at(s3d.material(s3d.box("white_bib", 74, 54, 76), *PAW_WHITE), y=154, z=154))

    # Angular head + green eyes + pink nose + upright triangular ears (width=180 via cheek tufts)
    parts.append(s3d.at(s3d.material(s3d.box("cat_head", 94, 90, 80), *VELVET_BLK), y=190, z=214))
    parts.append(s3d.at(s3d.material(s3d.box("cheek_tuft_l", 44, 40, 44), *VELVET_BLK), x=-68, y=190, z=226))
    parts.append(s3d.at(s3d.material(s3d.box("cheek_tuft_r", 44, 40, 44), *VELVET_BLK), x=68, y=190, z=226))
    parts.append(s3d.at(s3d.material(s3d.wedge("cat_muzzle", 54, 44, 42, top=16), *VELVET_BLK), y=250, z=218))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 14, 12, 14), *EYE_GREEN), x=-22, y=234, z=262))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 14, 12, 14), *EYE_GREEN), x=22, y=234, z=262))
    parts.append(s3d.at(s3d.material(s3d.box("nose_dot", 14, 12, 12), *NOSE_PINK), y=270, z=238))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_left", 28, 24, 44, top=0), *VELVET_BLK), x=-28, y=184, z=290))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_right", 28, 24, 44, top=0), *VELVET_BLK), x=28, y=184, z=290))

    return s3d.assembly("wild_alley_cat_walking", *parts)
