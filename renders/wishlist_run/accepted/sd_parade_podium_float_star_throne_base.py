"""Fourth of July parade float platform with star-spangled riser and top-hat centerpiece."""
import sand3d as s3d

FABRIC = ("fabric", "#2452B8")
RED = ("painted_metal", "#D82228")
WHITE = ("painted_metal", "#F4F0EA")
BLUE = ("painted_metal", "#1E3A8A")
GOLD = ("painted_metal", "#E8B830")

WIDTH = 1650
DEPTH = 2200


def build():
    parts = []
    # Flatbed chassis seated at z=0
    chassis = s3d.at(s3d.material(s3d.box("float_chassis", WIDTH, DEPTH, 220), *FABRIC), z=0)
    parts.append(chassis)

    # Tinsel skirt trim around flatbed
    skirt_f = s3d.at(s3d.material(s3d.box("tinsel_skirt_front", WIDTH + 20, 40, 160), *GOLD), y=-DEPTH // 2 - 10, z=30)
    skirt_b = s3d.at(s3d.material(s3d.box("tinsel_skirt_back", WIDTH + 20, 40, 160), *GOLD), y=DEPTH // 2 + 10, z=30)
    skirt_l = s3d.at(s3d.material(s3d.box("tinsel_skirt_left", 40, DEPTH + 20, 160), *GOLD), x=-WIDTH // 2 - 10, z=30)
    skirt_r = s3d.at(s3d.material(s3d.box("tinsel_skirt_right", 40, DEPTH + 20, 160), *GOLD), x=WIDTH // 2 + 10, z=30)
    parts.extend([skirt_f, skirt_b, skirt_l, skirt_r])

    # Stepped star-spangled riser on rear half
    riser_1 = s3d.at(s3d.material(s3d.box("riser_step_1", 1200, 900, 180), *RED), y=450, z=220)
    riser_2 = s3d.at(s3d.material(s3d.box("riser_step_2", 860, 600, 180), *WHITE), y=550, z=400)
    parts.extend([riser_1, riser_2])

    # Giant Uncle Sam top-hat centerpiece on riser
    with s3d.facets(8):
        hat_brim = s3d.at(s3d.material(s3d.cylinder("tophat_brim", 680, 40), *WHITE), y=550, z=580)
        hat_crown = s3d.at(s3d.material(s3d.cylinder("tophat_crown", 440, 560), *BLUE), y=550, z=620)
        hat_band = s3d.at(s3d.material(s3d.cylinder("tophat_band", 456, 120), *RED), y=550, z=660)
        hat_top = s3d.at(s3d.material(s3d.cylinder("tophat_top", 460, 40), *WHITE), y=550, z=1180)
        parts.extend([hat_brim, hat_crown, hat_band, hat_top])

    # Front star emblem plaque
    star_plaque = s3d.at(s3d.material(s3d.box("star_plaque", 420, 40, 160), *GOLD), y=-DEPTH // 2 - 20, z=40)
    parts.append(star_plaque)

    return s3d.assembly("sd_parade_podium_float_star_throne_base", *parts)
