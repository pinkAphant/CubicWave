"""Steaming Vietnamese pho noodle bowl alongside a fresh herb garnish plate."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F6F4EC")
BROTH = ("water", "#A86828")
NOODLE = ("snow", "#F4EED8")
BEEF = ("leather", "#6E3B24")
LIME = ("leaf", "#78C038")
BASIL = ("leaf", "#2A8A3E")


def build():
    parts = []
    with s3d.facets(12):
        # Main ceramic pho bowl (220 mm dia x 96 mm tall)
        bowl_outer = s3d.at(
            s3d.material(s3d.cone("pho_bowl", 130, 96, d2=220), *CERAMIC),
            x=-60,
            y=0,
            z=0,
        )
        bowl_cav = s3d.at(
            s3d.cone("pho_bowl_cav", 110, 84, d2=196),
            x=-60,
            y=0,
            z=14,
        )
        parts.append(s3d.cut(bowl_outer, bowl_cav))

        # Broth, noodles, beef slices, lime wedge, basil sprigs
        parts.append(s3d.at(s3d.material(s3d.cylinder("pho_broth", 188, 12), *BROTH), x=-60, y=0, z=56))
        parts.append(s3d.at(s3d.material(s3d.torus("noodle_ring", 110, 14), *NOODLE), x=-60, y=0, z=66))
        parts.append(s3d.at(s3d.material(s3d.box("beef_slice_1", 64, 36, 10), *BEEF), x=-96, y=-24, z=68, rz=24))
        parts.append(s3d.at(s3d.material(s3d.box("beef_slice_2", 64, 36, 10), *BEEF), x=-24, y=24, z=68, rz=-24))
        parts.append(s3d.at(s3d.material(s3d.wedge("lime_wedge", 44, 44, 24), *LIME), x=-104, y=44, z=68))
        parts.append(s3d.at(s3d.material(s3d.box("basil_sprig_1", 36, 20, 10), *BASIL), x=-24, y=-44, z=68))
        parts.append(s3d.at(s3d.material(s3d.box("basil_sprig_2", 36, 20, 10), *BASIL), x=-64, y=48, z=68))

        # Side garnish plate (120 mm dia x 24 mm tall)
        plate = s3d.at(
            s3d.material(s3d.cylinder("herb_plate", 120, 24), *CERAMIC),
            x=110,
            y=0,
            z=0,
        )
        parts.append(plate)
        parts.append(s3d.at(s3d.material(s3d.box("plate_basil", 64, 44, 16), *BASIL), x=110, y=0, z=24))

    return s3d.assembly("food_pho_bowl_herbs_plate", *parts)
