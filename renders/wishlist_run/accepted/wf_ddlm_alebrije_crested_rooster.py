"""Brightly painted rooster alebrije seated at z=0 (340x480x580 mm).

Purple plumage, oversized fanned rainbow tail feathers, golden beak.
"""
import sand3d as s3d

PURPLE = ("painted_metal", "#6E2585")
GOLD = ("painted_metal", "#E8B830")
RED = ("painted_metal", "#D42A2A")
TEAL = ("painted_metal", "#1F8A8A")
ORANGE = ("painted_metal", "#E86A1E")
GREEN = ("painted_metal", "#2E8A3E")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"rooster_foot_{sx}", 44, 60), *GOLD), x=sx * 55, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere(
            "rooster_body", 220), *PURPLE), z=50))
        parts.append(s3d.at(s3d.material(s3d.sphere(
            "rooster_head", 130), *PURPLE), y=-60, z=250))
        parts.append(s3d.at(s3d.material(s3d.cone(
            "rooster_beak", 44, 60, d2=10), *GOLD), y=-120, z=300, rx=90))
        for i, (cx, cz, mat) in enumerate(((-40, 430, RED), (0, 470, ORANGE), (40, 430, RED))):
            parts.append(s3d.at(s3d.material(s3d.cone(
                f"rooster_comb_{i}", 40, 90, d2=10), *mat), x=cx, y=-60, z=cz))
        for i, mat in enumerate((TEAL, ORANGE, GREEN, ORANGE, TEAL)):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"rooster_tail_{i}", 40, 20, 300), *mat), x=(i - 2) * 55, y=150, z=120, rx=-20))
    return s3d.assembly("wf_ddlm_alebrije_crested_rooster", *parts)
