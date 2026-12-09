"""Vintage ceramic black cat perched on a carved glowing jack-o-lantern."""
import sand3d as s3d

ORANGE = ("ceramic", "#ea580c")
BLACK = ("ceramic", "#141619")
GLOW = ("light", "#ffe45e")


def build():
    parts = []
    with s3d.facets(8):
        # Carved hollow ceramic pumpkin seated at z=0
        pumpkin = s3d.at(
            s3d.material(s3d.sphere("pumpkin_body", 180), *ORANGE),
            z=0,
        )
        cavity = s3d.at(s3d.sphere("pumpkin_cavity", 146), z=18)
        pumpkin = s3d.cut(pumpkin, cavity)
        parts.append(pumpkin)

        # Glowing inner candle light
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_glow", 112), *GLOW), z=18))

        # Pumpkin stem
        parts.append(s3d.at(s3d.material(s3d.cylinder("pumpkin_stem", 24, 34), *BLACK), z=168))

        # Wide-eyed arched black kitten seated atop the pumpkin
        cat_body = s3d.at(s3d.material(s3d.sphere("cat_body", 104), *BLACK), z=172)
        cat_head = s3d.at(s3d.material(s3d.sphere("cat_head", 76), *BLACK), z=224)
        ear_l = s3d.at(s3d.material(s3d.cone("cat_ear_l", 28, 34), *BLACK), x=-22, z=286)
        ear_r = s3d.at(s3d.material(s3d.cone("cat_ear_r", 28, 34), *BLACK), x=22, z=286)
        parts.extend([cat_body, cat_head, ear_l, ear_r])

        # Curled tail
        parts.append(s3d.at(s3d.material(s3d.cylinder("cat_tail", 22, 96), *BLACK), x=48, y=18, z=182, ry=-24))

    # Glowing cutout face on pumpkin front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("eye_l", 22, 16, 22), *GLOW), x=-32, y=-82, z=92))
    parts.append(s3d.at(s3d.material(s3d.box("eye_r", 22, 16, 22), *GLOW), x=32, y=-82, z=92))
    parts.append(s3d.at(s3d.material(s3d.box("grin", 64, 16, 16), *GLOW), y=-84, z=52))

    # Wide-eyed glowing yellow eyes on the cat
    parts.append(s3d.at(s3d.material(s3d.box("cat_eye_l", 14, 12, 14), *GLOW), x=-16, y=-34, z=252))
    parts.append(s3d.at(s3d.material(s3d.box("cat_eye_r", 14, 12, 14), *GLOW), x=16, y=-34, z=252))

    return s3d.assembly("hallow_ceramic_cat_jackolantern", *parts)
