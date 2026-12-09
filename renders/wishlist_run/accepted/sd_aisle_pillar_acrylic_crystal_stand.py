"""Modern clear-acrylic wedding centerpiece column with brass frame and hydrangea sphere."""
import sand3d as s3d

BRASS = ("brass", "#D6A83A")
GLASS = ("glass", "#E2F2F8")
FABRIC = ("fabric", "#F8F4EE")


def build():
    parts = []
    # Brass square base (320 x 320 x 40 at z=0)
    base = s3d.at(s3d.material(s3d.box("brass_base", 320, 320, 40), *BRASS), z=0)
    # Brass top frame (320 x 320 x 40 at z=920)
    top_frame = s3d.at(s3d.material(s3d.box("brass_top_frame", 320, 320, 40), *BRASS), z=920)
    parts.extend([base, top_frame])

    # Four clear glass rods (24 x 24 x 880 at z=40..920)
    with s3d.facets(4):
        for name, rx, ry in [
            ("glass_rod_fl", 0, -120),
            ("glass_rod_fr", 0, 120),
            ("glass_rod_l", -120, 0),
            ("glass_rod_r", 120, 0),
        ]:
            rod = s3d.at(s3d.material(s3d.cylinder(name, 24, 880), *GLASS), x=rx, y=ry, z=40)
            parts.append(rod)

    # Fabric hydrangea sphere (d=220 at z=960..1080)
    with s3d.facets(10):
        hydrangea = s3d.at(s3d.material(s3d.sphere("hydrangea_sphere", 220), *FABRIC), z=960)
        parts.append(hydrangea)

    return s3d.assembly("sd_aisle_pillar_acrylic_crystal_stand", *parts)
