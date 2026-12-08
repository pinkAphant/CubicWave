"""Gold-trimmed ceramic crescent-moon incense holder with brass star peg."""
import sand3d as s3d

CERAMIC = ("ceramic", "#283448")
BRASS = ("brass", "#c9a24b")


def build():
    parts = []
    with s3d.facets(12):
        # Curved ceramic crescent base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("crescent_base", 128, 24), *CERAMIC), z=0)
        cut = s3d.at(s3d.cylinder("crescent_cut", 104, 40), x=42, z=-4)
        parts.append(s3d.cut(base, cut))

        # Brass star peg seated on the crescent base
        star = s3d.at(s3d.material(s3d.extrude("brass_star_peg", s3d.polygon(5, 36), 28), *BRASS), x=-34, z=24)
        parts.append(star)

        # Curved brass ash dish cradled in the crescent
        dish = s3d.at(s3d.material(s3d.cylinder("ash_dish", 64, 16), *BRASS), x=18, z=24)
        parts.append(dish)

    return s3d.assembly("incense_crescent_moon", *parts)
