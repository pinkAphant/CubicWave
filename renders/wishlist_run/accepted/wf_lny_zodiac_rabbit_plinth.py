"""Lunar New Year zodiac statue: jade-green ceramic plinth with upright long-eared rabbit holding a mortar."""
import sand3d as s3d

JADE = ("ceramic", "#4EA678")
MORTAR = ("ceramic", "#2E5E46")


def build():
    parts = []
    # 320x320x180 mm jade-green ceramic plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("jade_plinth", 320, 320, 180), *JADE), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Upright seated jade rabbit body (z=180..520)
        body = s3d.at(s3d.material(s3d.cone("rabbit_body", 220, 340, d2=140), *JADE), z=180)
        # Round head (z=500..640)
        head = s3d.at(s3d.material(s3d.sphere("rabbit_head", 150), *JADE), z=500)
        # Two tall long ears (z=620..760)
        ear_l = s3d.at(s3d.material(s3d.cylinder("rabbit_ear_l", 44, 140), *JADE), x=-42, z=620)
        ear_r = s3d.at(s3d.material(s3d.cylinder("rabbit_ear_r", 44, 140), *JADE), x=42, z=620)
        # Front paws holding mortar
        paw_l = s3d.at(s3d.material(s3d.sphere("rabbit_paw_l", 56), *JADE), x=-60, y=-70, z=380)
        paw_r = s3d.at(s3d.material(s3d.sphere("rabbit_paw_r", 56), *JADE), x=60, y=-70, z=380)
        # Mortar held in front paws
        mortar = s3d.at(s3d.material(s3d.cylinder("rabbit_mortar", 110, 120), *MORTAR), y=-110, z=340)
        parts.extend([body, head, ear_l, ear_r, paw_l, paw_r, mortar])

    return s3d.assembly("wf_lny_zodiac_rabbit_plinth", *parts)
