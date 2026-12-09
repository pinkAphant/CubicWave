"""Horned iguana alebrije seated at z=0: orange scaled spine, branched antlers, striped tail."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F58A14")
TEAL = ("painted_metal", "#1F8A70")
CREAM = ("painted_metal", "#F2E3C6")
BLACK = ("painted_metal", "#22262C")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"haunch_{sx}", 90, 150, 110), *ORANGE), x=sx * 105, y=60, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"front_leg_{sx}", 56, 56, 150), *ORANGE), x=sx * 70, y=-110, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("body", 200), *ORANGE), y=20, z=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("head", 130), *ORANGE), y=-150, z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 24), *BLACK), x=-40, y=-205, z=250))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 24), *BLACK), x=40, y=-205, z=250))
        # branched antlers
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"antler_main_{sx}", 22, 22, 120), *CREAM), x=sx * 45, y=-130, z=290))
            parts.append(s3d.at(s3d.material(s3d.box(f"antler_fork_{sx}", 60, 20, 20), *CREAM), x=sx * 70, y=-130, z=380))
        # striped tail curving to +Y
        for i in range(5):
            mat = TEAL if i % 2 == 0 else CREAM
            parts.append(s3d.at(s3d.material(s3d.box(f"tail_seg_{i}", 70 - i * 8, 90, 70 - i * 8), *mat), y=120 + i * 75, z=40 + i * 12))
        # dorsal spine ridge
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.cone(f"spine_{i}", 40, 60, d2=8), *TEAL), y=-60 + i * 55, z=270 - i * 8))
    return s3d.assembly("wf_ddlm_alebrije_horned_lizard", *parts)
