"""Two-hose lounge chrome hookah seated at z=0 with bulbous glass vase."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#38A8B8")
FABRIC = ("fabric", "#2B3A4A")
CLAY = ("ceramic", "#8C4A32")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("hookah_foot", 180, 24), *CHROME))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vase_neck", 110, 140), *GLASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("vase_bulb", 220), *GLASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_lower", 34, 340), *CHROME), z=320))
        parts.append(s3d.at(s3d.material(s3d.cone("stem_crown", 48, 60, d2=76), *BRASS), z=660))
        parts.append(s3d.at(s3d.material(s3d.cone("clay_bowl", 42, 48, d2=76), *CLAY), z=712))
        # Twin opposing hose ports
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_port_l", 24, 50), *CHROME), x=-42, z=380, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_port_r", 24, 50), *CHROME), x=42, z=380, ry=-90))
    # Dual coiled fabric hoses (low-poly torus rings)
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.torus("hose_coil_l", 110, 16), *FABRIC), x=-110, z=320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("hose_coil_r", 110, 16), *FABRIC), x=110, z=320, rx=90))
    return s3d.assembly("hookah_twin_hose_lounge", *parts)
