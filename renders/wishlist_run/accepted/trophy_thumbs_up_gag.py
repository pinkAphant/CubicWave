"""Glossy gold thumbs-up gag statue on a stepped black marble pedestal."""
import sand3d as s3d

GOLD = ("painted_metal", "#E6BE42")
MARBLE = ("marble", "#282A2E")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped black marble pedestal (78 x 78 x 32)
        base1 = s3d.at(s3d.material(s3d.box("marble_base_1", 78, 78, 16), *MARBLE), z=0)
        base2 = s3d.at(s3d.material(s3d.box("marble_base_2", 62, 62, 16), *MARBLE), z=16)
        parts.extend([base1, base2])

        # Gold fist block (36 x 36 x 44) seated on base2 at z=32
        fist = s3d.at(s3d.material(s3d.box("gold_fist", 36, 36, 44), *GOLD), z=32)
        parts.append(fist)

        # Four raised gold finger ridges on the front (-Y) face
        for i in range(4):
            ridge = s3d.at(
                s3d.material(s3d.box(f"finger_ridge_{i}", 28, 12, 10), *GOLD),
                x=0,
                y=-22,
                z=42 + i * 10,
            )
            parts.append(ridge)

        # Chunky gold thumb rising on the +X side to z=152
        thumb = s3d.at(s3d.material(s3d.box("gold_thumb", 22, 22, 76), *GOLD), x=28, z=76)
        parts.append(thumb)

    return s3d.assembly("trophy_thumbs_up_gag", *parts)
