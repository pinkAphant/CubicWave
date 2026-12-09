"""Outdoor flocked-pine holiday lamppost with red bow seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
GLASS = ("glass", "#E6F4F8")
LIGHT = ("light", "#FFE45E")
PINE = ("plastic", "#215732")
RED = ("velvet", "#C92A2A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("post_base", 340, 60), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_post", 110, 1320), *STEEL), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_floor", 220, 24), *STEEL), z=1380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 120, 180), *LIGHT), z=1404))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_roof", 260, 40), *STEEL), z=1584))
        parts.append(s3d.at(s3d.material(s3d.cone("roof_cap", 260, 56, d2=24), *STEEL), z=1624))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial", 40), *RED), z=1640))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"lantern_pane_{i}", 12, 12, 180), *GLASS), x=0, y=90, z=1404, rz=i * 60))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_garland_{i}", 150, 150, 30), *PINE), z=300 + i * 280))
        parts.append(s3d.at(s3d.material(s3d.box("bow_left", 70, 30, 70), *RED), x=-45, y=-65, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box("bow_right", 70, 30, 70), *RED), x=45, y=-65, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box("bow_knot", 40, 40, 40), *RED), y=-70, z=1335))
    return s3d.assembly("xmas_frosty_lantern_post", *parts)
