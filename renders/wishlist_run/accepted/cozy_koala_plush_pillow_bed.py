"""Oversized plush koala stuffed animal sitting against throw pillows."""
import sand3d as s3d

FABRIC = ("fabric", "#8C949C")
NOSE = ("fabric", "#1E2024")
VELVET = ("velvet", "#4A6FA5")


def build():
    parts = []
    with s3d.facets(8):
        # Plush round body seated at z=0
        body = s3d.at(s3d.sphere("koala_body", 220), z=0)
        parts.append(s3d.material(body, *FABRIC))

        # Plush head
        head = s3d.at(s3d.sphere("koala_head", 180), z=180)
        parts.append(s3d.material(head, *FABRIC))

        # Big fluffy round ears
        for side, sx in [("left", -1), ("right", 1)]:
            ear = s3d.at(s3d.sphere(f"koala_ear_{side}", 96), x=sx * 90, z=244)
            parts.append(s3d.material(ear, *FABRIC))

        # Oval nose
        nose = s3d.at(s3d.sphere("koala_nose", 48), y=-82, z=240)
        parts.append(s3d.material(nose, *NOSE))

        # Plush paws resting forward
        for side, sx in [("left", -1), ("right", 1)]:
            paw = s3d.at(s3d.sphere(f"koala_paw_{side}", 64), x=sx * 64, y=-64, z=24)
            parts.append(s3d.material(paw, *FABRIC))

    with s3d.facets(4):
        # Velvet throw pillow behind the koala
        pillow = s3d.at(s3d.chamfer(s3d.box("velvet_pillow", 260, 120, 220), 24), y=120, z=0)
        parts.append(s3d.material(pillow, *VELVET))

    return s3d.assembly("cozy_koala_plush_pillow_bed", *parts)
