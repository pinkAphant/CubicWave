"""Vintage painted_metal rotating color-wheel projector seated at z=0 with glass segmented wheel and light lamp."""
import sand3d as s3d

METAL = ("painted_metal", "#3C4854")
GLASS = ("glass", "#FF4E8A")
LAMP = ("light", "#FFFFFF")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("projector_base", 260, 24), *METAL), z=0)
        pedestal = s3d.at(s3d.material(s3d.cylinder("projector_pedestal", 120, 110), *METAL), z=24)
        parts.extend([base, pedestal])

    # Projector head housing (240 x 140 x 126 at z=134)
    head = s3d.at(s3d.material(s3d.box("projector_head", 240, 140, 126), *METAL), z=134)
    parts.append(head)

    # Projector lens barrel + glowing lamp on +X face
    with s3d.facets(8):
        lens = s3d.at(
            s3d.material(s3d.cylinder("projector_lens", 76, 48), *GLASS),
            x=120, z=197, ry=90,
        )
        lamp = s3d.at(
            s3d.material(s3d.cylinder("projector_lamp", 48, 24), *LAMP),
            x=168, z=197, ry=90,
        )
        parts.extend([lens, lamp])

    return s3d.assembly("fx_color_wheel_proj", *parts)
