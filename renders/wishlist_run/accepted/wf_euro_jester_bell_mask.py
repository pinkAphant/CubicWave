"""Venetian jester mask with 5 belled fabric horns seated at z=0."""
import sand3d as s3d

WIDTH = 340
DEPTH = 220
HEIGHT = 380

CERAMIC = ("ceramic", "#F2EBE0")
VELVET_PURPLE = ("velvet", "#6E2585")
VELVET_RED = ("velvet", "#D62424")
BRASS = ("brass", "#D6A84A")
EYE_DARK = ("painted_metal", "#1E2026")


def build():
    parts = []
    # Mask face shell (220 x 44 x 220 at y=+20, z=0..220)
    face = s3d.at(
        s3d.material(s3d.box("jester_mask_face", 220, 44, 220), *CERAMIC),
        y=20,
        z=0,
    )
    parts.append(face)

    # Eye cutouts & dark eye sockets
    for side, sx in [("left", -52), ("right", 52)]:
        eye = s3d.at(
            s3d.material(s3d.box(f"jester_eye_{side}", 44, 16, 28), *EYE_DARK),
            x=sx,
            y=-2,
            z=118,
        )
        parts.append(eye)

    # Smiling mouth relief
    mouth = s3d.at(
        s3d.material(s3d.box("jester_smile", 76, 16, 18), *EYE_DARK),
        y=-2,
        z=42,
    )
    parts.append(mouth)

    # 5 belled fabric horns (3 on top reaching z=380, 2 side horns reaching x=+-170)
    horn_specs = [
        ("center", 0, 140, 240, VELVET_PURPLE),
        ("inner_l", -68, 120, 190, VELVET_RED),
        ("inner_r", 68, 120, 190, VELVET_RED),
        ("outer_l", -136, 90, 120, VELVET_RED),
        ("outer_r", 136, 90, 120, VELVET_PURPLE),
    ]
    with s3d.facets(8):
        for name, hx, hy, hz, mat in horn_specs:
            horn = s3d.at(
                s3d.material(s3d.cylinder(f"jester_horn_{name}", 28, hz), *mat),
                x=hx,
                y=hy,
                z=200,
            )
            bell = s3d.at(
                s3d.material(s3d.sphere(f"jester_bell_{name}", 36), *BRASS),
                x=hx,
                y=hy,
                z=200 + hz - 18,
            )
            parts.extend([horn, bell])

    return s3d.assembly("wf_euro_jester_bell_mask", *parts)
