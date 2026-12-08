"""Elven Silver Silk Banner 620x420x2340 mm seated at z=0: slender curved chrome crescent pole suspending a flowing pale-teal leaf-cut silk banner."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
SILK = ("fabric", "#48B8A8")
EMBLEM = ("brass", "#E0B84C")


def build():
    parts = []
    with s3d.facets(10):
        # Slender chrome crescent pole seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("crescent_base", 240, 40), *CHROME), x=-180, z=0)
        shaft = s3d.at(s3d.material(s3d.cylinder("crescent_shaft", 36, 2260), *CHROME), x=-180, z=40)
        crescent = s3d.at(s3d.material(s3d.torus("crescent_arc", 220, 28), *CHROME), x=-180, z=2230, rx=90)
        parts.extend([base, shaft, crescent])

        # Flowing pale-teal leaf-cut silk banner (620 mm wide)
        banner = s3d.at(s3d.material(s3d.box("silk_banner", 620, 16, 1240), *SILK), x=130, y=0, z=960)
        parts.append(banner)

        # Leaf-cut swallowtail bottom tip reaching z=0
        tip = s3d.at(s3d.material(s3d.wedge("silk_swallowtail", 620, 16, 220), *SILK), x=130, y=0, z=0)
        parts.append(tip)

        # Brass elven leaf emblem
        emb = s3d.at(s3d.material(s3d.box("leaf_emblem", 120, 24, 320), *EMBLEM), x=130, y=-10, z=1420)
        parts.append(emb)

    return s3d.assembly("guild_banner_elven_silk", *parts)
