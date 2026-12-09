"""Accordion-scissor spring boxing glove prank toy with oak X-lattice and red leather glove."""
import sand3d as s3d

OAK = ("oak", "#8C6238")
LEATHER = ("leather", "#C92A2E")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Base oak plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("oak_base_plinth", 68, 110, 14), *OAK), y=-42, z=0))

    # Accordion X-lattice scissor arms (z=14..115)
    for i in range(4):
        zc = 22 + i * 24
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_bar_a_{i}", 10, 68, 10), *OAK), x=-22, y=20, z=zc, rx=38))
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_bar_b_{i}", 10, 68, 10), *OAK), x=22, y=20, z=zc, rx=-38))
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_pivot_{i}", 56, 12, 10), *STEEL), y=20, z=zc))

    # Padded red leather mini boxing glove at top (z=115..195)
    parts.append(s3d.at(s3d.material(s3d.box("glove_cuff", 56, 56, 26), *LEATHER), y=20, z=115))
    parts.append(s3d.at(s3d.material(s3d.box("glove_mitt", 68, 76, 54), *LEATHER), y=20, z=141))
    parts.append(s3d.at(s3d.material(s3d.box("glove_thumb", 20, 28, 24), *LEATHER), x=-34, y=6, z=148))

    return s3d.assembly("boxing_glove_spring_toy", *parts)
