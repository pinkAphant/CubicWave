"""Charming tabletop winter snowman figurine with scarf, carrot nose, and tilted top hat."""
import sand3d as s3d

SNOW = ("snow", "#F4F7FA")
COAL = ("plastic", "#22252A")
CARROT = ("plastic", "#EE7424")
SCARF_RED = ("fabric", "#C9322C")
STICK_BARK = ("bark", "#5E4328")
HAT_VELVET = ("velvet", "#23252A")


def make_snowball(name, dia, height):
    with s3d.facets(8):
        s0 = s3d.at(s3d.circle(int(dia * 0.62)), z=0)
        s1 = s3d.at(s3d.circle(dia), z=int(height * 0.45))
        s2 = s3d.at(s3d.circle(int(dia * 0.56)), z=height)
        return s3d.material(s3d.loft(name, s0, s1, s2), *SNOW)


def build():
    parts = []
    # 3 stacked snowballs seated flat at z=0
    parts.append(s3d.at(make_snowball("snow_bottom", 180, 124), z=0))
    parts.append(s3d.at(make_snowball("snow_middle", 136, 98), z=110))
    parts.append(s3d.at(make_snowball("snow_head", 96, 76), z=198))

    # Coal belly buttons
    for idx, (bz, by) in enumerate(((134, -62), (156, -64), (178, -54)), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"coal_button_{idx}", 12, 12, 12), *COAL), y=by, z=bz))

    # Coal eyes
    for side, ex in (("left", -16), ("right", 16)):
        parts.append(s3d.at(s3d.material(s3d.box(f"eye_{side}", 12, 14, 12), *COAL), x=ex, y=-39, z=242))

    # Orange cone carrot nose
    with s3d.facets(6):
        nose = s3d.material(s3d.cone("carrot_nose", 16, 36), *CARROT)
        parts.append(s3d.at(nose, y=-48, z=228, rx=-90))

    # Crimson scarf wrap collar + hanging tail
    with s3d.facets(6):
        scarf_ring = s3d.material(s3d.cylinder("scarf_collar", 104, 22), *SCARF_RED)
        parts.append(s3d.at(scarf_ring, z=194))
    parts.append(s3d.at(s3d.material(s3d.box("scarf_tail", 24, 14, 58), *SCARF_RED), x=28, y=-54, z=146, rz=-12))

    # Stubby bark stick arms tucked inside X=+-90 and anchored into snow_middle (r=66)
    with s3d.facets(6):
        arm_l = s3d.material(s3d.cylinder("stick_arm_left", 12, 40), *STICK_BARK)
        arm_r = s3d.material(s3d.cylinder("stick_arm_right", 12, 40), *STICK_BARK)
        parts.append(s3d.at(arm_l, x=-50, z=158, ry=-42))
        parts.append(s3d.at(arm_r, x=50, z=158, ry=42))

    # Tilted black velvet top hat with red band (max z ~ 320 mm)
    with s3d.facets(6):
        hat_brim = s3d.material(s3d.cylinder("top_hat_brim", 112, 10), *HAT_VELVET)
        hat_band = s3d.material(s3d.cylinder("top_hat_band", 78, 12), *SCARF_RED)
        hat_crown = s3d.material(s3d.cylinder("top_hat_crown", 74, 34), *HAT_VELVET)
        parts.append(s3d.at(hat_brim, x=4, z=264, ry=6))
        parts.append(s3d.at(hat_band, x=6, z=274, ry=6))
        parts.append(s3d.at(hat_crown, x=9, z=286, ry=6))

    return s3d.assembly("hol_snowman_tabletop", *parts)
