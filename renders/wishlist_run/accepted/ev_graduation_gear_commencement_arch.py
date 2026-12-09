"""Stylized low-poly graduation gear commencement arch with fluted marble columns, ivy garland, and ribbon."""
import sand3d as s3d

MARBLE = ("marble", "#E4E0D8")
LEAF = ("leaf", "#326838")
RIBBON = ("fabric", "#C82828")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        # Base plinth slab seated at z=0
        plinth = s3d.at(s3d.material(s3d.box("marble_plinth", 2600, 650, 120), *MARBLE), z=0)
        parts.append(plinth)

        # Left & right fluted marble columns (z=120..2050)
        for side, cx in [("left", -980), ("right", 980)]:
            col_base = s3d.at(s3d.material(s3d.box(f"col_base_{side}", 340, 340, 100), *MARBLE), x=cx, z=120)
            col_shaft = s3d.at(s3d.material(s3d.cylinder(f"col_shaft_{side}", 240, 1830), *MARBLE), x=cx, z=220)
            col_cap = s3d.at(s3d.material(s3d.box(f"col_cap_{side}", 360, 360, 100), *MARBLE), x=cx, z=2050)
            parts.extend([col_base, col_shaft, col_cap])

        # Top architrave beam (z=2150..2320)
        architrave = s3d.at(s3d.material(s3d.box("architrave_beam", 2480, 320, 170), *MARBLE), z=2150)
        parts.append(architrave)

        # Crown pediment gear-tooth crest (z=2320..2750)
        pediment = s3d.at(s3d.material(s3d.wedge("pediment_crown", 1400, 280, 260, top=220), *MARBLE), z=2320)
        parts.append(pediment)
        for i, tx in enumerate([-520, -260, 0, 260, 520]):
            tooth = s3d.at(s3d.material(s3d.box(f"gear_tooth_{i}", 120, 140, 120), *GOLD), x=tx, z=2630)
            parts.append(tooth)

        # Leaf garland swags draped across architrave
        for i, gx in enumerate([-620, 0, 620]):
            swag = s3d.at(s3d.material(s3d.box(f"ivy_swag_{i}", 480, 120, 140), *LEAF), x=gx, y=-180, z=2080)
            parts.append(swag)

        # Crimson graduation ribbon tie on center column
        ribbon = s3d.at(s3d.material(s3d.box("crimson_ribbon", 280, 280, 120), *RIBBON), x=-980, z=1100)
        parts.append(ribbon)

    return s3d.assembly("ev_graduation_gear_commencement_arch", *parts)
