"""Oni Demon Kabuto Helm with tiered neck guard, brass crescent crest, and snarling mask."""
import sand3d as s3d

HELM_DARK = ("painted_metal", "#28242C")
BRASS = ("brass", "#E2B44C")
MASK_RED = ("painted_metal", "#A82424")
EYE_GLOW = ("light", "#FF5238")
STEEL = ("steel", "#383D45")


def build():
    parts = []
    with s3d.facets(10):
        # Tiered neck-guard plates (shikoro) seated at z=0
        for i in range(4):
            d = 360 - i * 26
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"neck_plate_{i}", d, 18), *HELM_DARK), z=i * 18))

        # Dome helmet bowl (z=72..270)
        parts.append(s3d.at(s3d.material(s3d.sphere("helmet_dome", 240), *HELM_DARK), z=72))

        # Snarling oni face mask (front -Y)
        parts.append(s3d.at(s3d.material(s3d.box("oni_mask", 150, 26, 120), *MASK_RED), y=-112, z=110))
        parts.append(s3d.at(s3d.material(s3d.box("fang_l", 18, 18, 42), *BRASS), x=-34, y=-122, z=100))
        parts.append(s3d.at(s3d.material(s3d.box("fang_r", 18, 18, 42), *BRASS), x=34, y=-122, z=100))
        parts.append(s3d.at(s3d.material(s3d.box("eye_l", 34, 14, 20), *EYE_GLOW), x=-42, y=-122, z=176))
        parts.append(s3d.at(s3d.material(s3d.box("eye_r", 34, 14, 20), *EYE_GLOW), x=42, y=-122, z=176))

        # Brass crescent brow crest (maedate) reaching z=380
        parts.append(s3d.at(s3d.material(s3d.box("crest_bar", 210, 18, 22), *BRASS), y=-90, z=230))
        parts.append(s3d.at(s3d.material(s3d.box("crest_horn_l", 22, 22, 130), *BRASS), x=-95, y=-90, z=230, ry=-18))
        parts.append(s3d.at(s3d.material(s3d.box("crest_horn_r", 22, 22, 130), *BRASS), x=95, y=-90, z=230, ry=18))
        parts.append(s3d.at(s3d.material(s3d.box("crest_center", 36, 26, 110), *BRASS), y=-90, z=250))

    return s3d.assembly("rpg_helm_oni_kabuto", *parts)
