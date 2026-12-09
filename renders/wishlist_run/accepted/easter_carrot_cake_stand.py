"""Two-layer cream-cheese frosted carrot cake on a ceramic pedestal stand."""
import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
SNOW = ("snow", "#fef9c3")
OAK = ("oak", "#c8a97e")
ORANGE = ("plastic", "#f97316")


def build():
    parts = []
    with s3d.facets(8):
        # Pedestal stand (270 x 270 x 240 mm)
        foot = s3d.at(s3d.material(s3d.cylinder("stand_foot", 150, 18), *CERAMIC), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("stand_stem", 44, 100), *CERAMIC), z=18)
        plate = s3d.at(s3d.material(s3d.cylinder("stand_plate", 270, 18), *CERAMIC), z=118)
        parts.extend([foot, stem, plate])

        # Lower cake layer (z=136..186)
        cake_low = s3d.at(s3d.material(s3d.cylinder("cake_lower", 220, 50), *SNOW), z=136)
        # Upper cake layer (z=186..226)
        cake_high = s3d.at(s3d.material(s3d.cylinder("cake_upper", 180, 40), *SNOW), z=186)
        parts.extend([cake_low, cake_high])

        # Walnut crumb ring around lower cake layer (z=136..186)
        for i in range(8):
            import math
            ang = i * (2 * math.pi / 8)
            cx = round(114 * math.cos(ang))
            cy = round(114 * math.sin(ang))
            crumb = s3d.at(s3d.material(s3d.box(f"walnut_crumb_{i}", 16, 16, 16), *OAK), x=cx, y=cy, z=152)
            parts.append(crumb)

        # Icing carrots on top (z=226..240)
        for i, cx in enumerate([-48, 0, 48]):
            carrot = s3d.at(s3d.material(s3d.cone(f"icing_carrot_{i}", 24, 14, d2=8), *ORANGE), x=cx, y=0, z=226)
            parts.append(carrot)

    return s3d.assembly("easter_carrot_cake_stand", *parts)
