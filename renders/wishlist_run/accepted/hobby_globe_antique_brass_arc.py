"""Antique desktop world globe on turned mahogany base and brass meridian arc."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
OCEAN = ("ceramic", "#D9C8A8")
LAND = ("leaf", "#5C8A4E")


def build():
    parts = []
    with s3d.facets(8):
        # Turned mahogany base seated at z=0
        base_foot = s3d.at(s3d.material(s3d.cylinder("globe_base_foot", 240, 24), *WALNUT), z=0)
        base_stem = s3d.at(s3d.material(s3d.cylinder("globe_base_stem", 110, 48), *WALNUT), z=24)
        base_cup = s3d.at(s3d.material(s3d.cylinder("globe_base_cup", 140, 24), *WALNUT), z=72)
        parts.extend([base_foot, base_stem, base_cup])

        # Brass meridian C-ring arc (240 mm wide)
        arc_outer = s3d.at(s3d.material(s3d.cylinder("meridian_arc_outer", 240, 16), *BRASS), z=230, rx=90)
        arc_cut = s3d.at(s3d.cylinder("meridian_arc_cut", 204, 24), z=230, rx=90)
        arc_ring = s3d.cut(arc_outer, arc_cut)
        # Cut lower half of the C-ring so it forms an arc cradle
        lower_cut = s3d.at(s3d.box("meridian_lower_cut", 260, 40, 140), z=90)
        arc_ring = s3d.cut(arc_ring, lower_cut)
        parts.append(arc_ring)

        # Tilted ocean sphere + continent patches
        sphere = s3d.at(s3d.material(s3d.sphere("ocean_sphere", 180), *OCEAN), z=180, ry=23.5)
        parts.append(sphere)

        for i, (lx, ly, lz, dw, dh) in enumerate([
            (-45, -78, 240, 64, 56),
            (38, -72, 270, 52, 68),
            (68, 42, 220, 58, 52),
            (-52, 56, 280, 48, 44),
        ]):
            patch = s3d.at(s3d.material(s3d.box(f"continent_patch_{i}", dw, 18, dh), *LAND), x=lx, y=ly, z=lz)
            parts.append(patch)

    return s3d.assembly("hobby_globe_antique_brass_arc", *parts)
