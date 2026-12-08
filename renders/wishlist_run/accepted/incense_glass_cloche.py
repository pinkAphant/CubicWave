"""Walnut-base incense burner seated at z=0 covered by a tall vented glass cloche bell jar."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#D8A84E")
ASH = ("ceramic", "#9A948C")


def build():
    parts = []
    with s3d.facets(12):
        # Walnut base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("walnut_base", 116, 24), *WALNUT), z=0)
        parts.append(base)

        # Brass ash cup recessed into base
        ash_cup = s3d.at(s3d.material(s3d.cylinder("brass_ash_cup", 64, 16), *BRASS), z=24)
        parts.append(ash_cup)

        # Glowing incense cone
        cone = s3d.at(s3d.material(s3d.cone("incense_cone", 22, 48, d2=2), *ASH), z=40)
        parts.append(cone)

        # Tall vented glass cloche bell jar (hollowed cylinder + domed top)
        cloche_outer = s3d.at(s3d.material(s3d.cylinder("glass_cloche", 104, 150), *GLASS), z=24)
        cloche_cut = s3d.at(s3d.cylinder("cloche_cavity", 92, 144), z=24)
        cloche = s3d.cut(cloche_outer, cloche_cut)
        parts.append(cloche)

        with s3d.facets(8):
            dome = s3d.at(s3d.material(s3d.dome("cloche_dome", 104, 36), *GLASS), z=174)
            parts.append(dome)

    return s3d.assembly("incense_glass_cloche", *parts)
