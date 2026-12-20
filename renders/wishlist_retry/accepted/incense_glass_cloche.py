"""Walnut-base incense burner covered by a tall vented glass cloche bell jar."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
BRASS = ("brass", "#D4A446")
GLASS = ("glass", "#D8EEF4")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.cylinder("walnut_base", 116, 26)
        parts.append(s3d.at(s3d.material(base, *WALNUT), z=0))

        dish = s3d.cylinder("brass_dish", 96, 12)
        parts.append(s3d.at(s3d.material(dish, *BRASS), z=26))

        # Hollow glass cloche bell jar (outer d=104, inner d=84, h=172)
        cloche_outer = s3d.cylinder("glass_cloche_outer", 104, 172)
        cloche_cut = s3d.at(s3d.cylinder("glass_cloche_cut", 84, 162), z=-2)
        cloche = s3d.cut(cloche_outer, cloche_cut)
        parts.append(s3d.at(s3d.material(cloche, *GLASS), z=38))

        # Brass finial knob on top of cloche
        finial = s3d.sphere("cloche_finial", 24)
        parts.append(s3d.at(s3d.material(finial, *BRASS), z=210))

    return s3d.assembly("incense_glass_cloche", *parts)
