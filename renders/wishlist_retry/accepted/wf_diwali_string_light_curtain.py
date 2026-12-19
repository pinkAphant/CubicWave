"""Cascading fairy-light curtain frame seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#C9983E")
BULB = ("light", "#FFD266")


def build():
    parts = []
    # Top brass rail at z=1760..1800
    parts.append(s3d.at(s3d.material(s3d.box("curtain_top_rail", 2000, 40, 40), *BRASS), z=1760))
    # 10 vertical wire strands with 6 glowing micro-bulbs each
    with s3d.facets(4):
        for i in range(10):
            sx = -900 + i * 200
            strand_len = 1200 + (i % 3) * 200
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wire_strand_{i}", 10, strand_len), *BRASS), x=sx, z=1760 - strand_len))
            for j in range(6):
                bz = 1700 - j * (strand_len // 6)
                parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_{i}_{j}", 24), *BULB), x=sx, z=bz))
    return s3d.assembly("wf_diwali_string_light_curtain", *parts)
