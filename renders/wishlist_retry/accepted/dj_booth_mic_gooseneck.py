"""Weighted steel push-to-talk DJ desk mic base with flexible chrome gooseneck and mesh capsule."""
import sand3d as s3d

STEEL = ("steel", "#2e3238")
CHROME = ("chrome", "#b8c0c8")
MESH = ("steel", "#1c1f24")
LED = ("light", "#ff3b30")

W, D, H = 120, 140, 380


def build():
    parts = []
    # Weighted steel base seated at z=0
    base = s3d.at(s3d.material(s3d.box("desk_mic_base", 120, 140, 24), *STEEL), z=0)
    parts.append(base)

    # Gooseneck stem rising from base
    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("gooseneck_stem", 16, 240), *CHROME), x=-24, y=20, z=24)
        parts.append(stem)

        # Articulated upper gooseneck boom angled forward/up
        boom = s3d.at(s3d.material(s3d.cylinder("gooseneck_boom", 16, 140), *CHROME), x=-24, y=20, z=250, rx=38)
        parts.append(boom)

        # Mesh capsule head
        capsule = s3d.at(s3d.material(s3d.sphere("mic_capsule", 48), *MESH), x=-24, y=-48, z=332)
        parts.append(capsule)

    # Push-to-talk button on base
    ptt = s3d.at(s3d.material(s3d.box("push_to_talk_btn", 28, 22, 14), *LED), x=28, y=-36, z=24)
    parts.append(ptt)

    return s3d.assembly("dj_booth_mic_gooseneck", *parts)
