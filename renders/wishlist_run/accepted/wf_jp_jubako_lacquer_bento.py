"""Three-tier black-and-gold lacquer jubako bento box with brass cranes and silk cord."""
import sand3d as s3d

LACQUER = ("painted_metal", "#1B1D22")
BRASS = ("brass", "#D6A84A")
SILK = ("fabric", "#B82A2A")


def build():
    parts = []
    with s3d.facets(8):
        # Three stacked square lacquer tiers (240 x 240 x 240) + lid (20 mm)
        for i in range(3):
            z0 = i * 80
            parts.append(s3d.at(s3d.material(s3d.box(f"tier_{i}", 240, 240, 76), *LACQUER), z=z0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tier_rim_{i}", 244, 244, 8), *BRASS), z=z0 + 72))
        parts.append(s3d.at(s3d.material(s3d.box("bento_lid", 240, 240, 20), *LACQUER), z=240))

        # Brass crane motifs on front face of each tier
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"crane_{i}", 48, 10, 36), *BRASS), x=-40, y=-122, z=i * 80 + 20))
            parts.append(s3d.at(s3d.material(s3d.box(f"crane_wing_{i}", 36, 10, 20), *BRASS), x=20, y=-122, z=i * 80 + 32))

        # Silk cord wrap across the front
        parts.append(s3d.at(s3d.material(s3d.box("silk_cord", 244, 12, 16), *SILK), y=-122, z=120))
    return s3d.assembly("wf_jp_jubako_lacquer_bento", *parts)
