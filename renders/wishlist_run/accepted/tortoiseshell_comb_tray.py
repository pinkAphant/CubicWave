"""Wide-tooth amber tortoiseshell comb resting on a slim vanity dish."""
import sand3d as s3d

AMBER = ("plastic", "#8C4E24")
MARBLE = ("marble", "#EAECEF")


def build():
    parts = []
    with s3d.facets(8):
        dish = s3d.at(s3d.cylinder("marble_vanity_dish", 185, 10), z=0)
        parts.append(s3d.material(dish, *MARBLE))

    # Slim comb spine seated on the dish at z=10
    spine = s3d.at(s3d.box("comb_spine", 150, 10, 6), z=10)
    parts.append(s3d.material(spine, *AMBER))

    # Wide-tooth comb teeth (12 teeth across 150 mm)
    for i in range(12):
        tx = -66 + i * 12
        tooth = s3d.at(s3d.box(f"comb_tooth_{i}", 6, 42, 6), x=tx, y=24, z=10)
        parts.append(s3d.material(tooth, *AMBER))

    return s3d.assembly("tortoiseshell_comb_tray", *parts)
