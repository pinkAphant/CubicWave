"""St. Patrick's parade emerald shamrock arch with clover crest."""
import sand3d as s3d

EMERALD = ("painted_metal", "#1F8A42")
GOLD = ("brass", "#E0B43E")
WHITE = ("painted_metal", "#F4F6F8")


def build():
    parts = []
    # Twin lattice truss columns at x = +/-1020 (width 160 -> outer X = 2200)
    for side, cx in [("left", -1020), ("right", 1020)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_col_{side}", 160, 160, 2040), *EMERALD), x=cx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_foot_{side}", 160, 460, 40), *GOLD), x=cx, z=0))

    # Top horizontal truss beam (z = 2040..2200)
    parts.append(s3d.at(s3d.material(s3d.box("truss_top_beam", 2200, 160, 160), *EMERALD), z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("truss_gold_trim", 2200, 176, 30), *GOLD), z=2170))

    # Giant three-leaf clover crest centered at z = 2200 (top at z = 2350)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_leaf_top", 300), *EMERALD), x=0, z=2050))
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_leaf_left", 300), *EMERALD), x=-150, z=2050))
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_leaf_right", 300), *EMERALD), x=150, z=2050))
        parts.append(s3d.at(s3d.material(s3d.cylinder("clover_stem", 44, 120), *GOLD), x=0, z=2040))

    return s3d.assembly("wf_euro_stpat_clover_arch", *parts)
