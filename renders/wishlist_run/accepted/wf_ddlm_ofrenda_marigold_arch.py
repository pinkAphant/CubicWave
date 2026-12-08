"""Arched marigold-framed ofrenda with 3-tier altar and papel picado fringe."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
MARIGOLD = ("plastic", "#F58A14")
CRIMSON = ("fabric", "#B81D24")
PINE = ("pine", "#C89B62")
PAPER = ("fabric", "#22252A")


def build():
    parts = []
    # 3-tier walnut altar seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_1", 1450, 720, 260), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_2", 1180, 560, 240), *WALNUT), y=60, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_3", 920, 420, 220), *WALNUT), y=110, z=500))

    # Thick orange cempasuchil floral hoop arch (1450 x 2150)
    with s3d.facets(12):
        arch_outer = s3d.at(s3d.cylinder("marigold_arch_outer", 1450, 140), x=0, y=140, z=1425, rx=90)
        arch_cut = s3d.at(s3d.cylinder("marigold_arch_cut", 1150, 180), x=0, y=160, z=1425, rx=90)
        arch_ring = s3d.cut(arch_outer, arch_cut)
        arch_lower = s3d.at(s3d.box("marigold_arch_lower", 1450, 140, 1425), x=0, y=70, z=0)
        arch_frame = s3d.material(s3d.intersect(arch_ring, arch_lower), *MARIGOLD)
        parts.append(arch_frame)

    # Crimson fabric altar cloth draped over tier 3
    parts.append(s3d.at(s3d.material(s3d.box("altar_cloth", 940, 440, 24), *CRIMSON), y=110, z=716))

    # Papel picado fringe across arch top
    parts.append(s3d.at(s3d.material(s3d.box("papel_picado_fringe", 1160, 16, 180), *PAPER), y=-20, z=1820))

    return s3d.assembly("wf_ddlm_ofrenda_marigold_arch", *parts)
