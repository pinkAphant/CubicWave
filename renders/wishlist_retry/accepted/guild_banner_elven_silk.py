"""Elven Silver Silk Banner 620x420x2340 mm seated at z=0: slender curved chrome crescent pole suspending a flowing pale-teal leaf-cut silk banner."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
TEAL = ("fabric", "#48B8A8")
DARK = ("steel", "#2B3038")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("plinth_base", 420, 60), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crescent_pole", 44, 2280), *CHROME), x=-180, z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("crescent_finial", 90), *CHROME), x=-180, z=2250))
        parts.append(s3d.at(s3d.material(s3d.box("crescent_arm", 220, 36, 40), *CHROME), x=-70, z=2220))
        parts.append(s3d.at(s3d.material(s3d.box("crescent_drop", 40, 36, 120), *CHROME), x=40, z=2120))
        parts.append(s3d.at(s3d.material(s3d.box("silk_banner_main", 420, 16, 1280), *TEAL), x=40, z=860))
        parts.append(s3d.at(s3d.material(s3d.wedge("silk_leaf_left", 120, 16, 220, top=0), *TEAL), x=-110, z=640))
        parts.append(s3d.at(s3d.material(s3d.wedge("silk_leaf_right", 120, 16, 220, top=0), *TEAL), x=190, z=640))
    return s3d.assembly("guild_banner_elven_silk", *parts)
