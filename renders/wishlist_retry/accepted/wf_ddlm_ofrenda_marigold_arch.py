"""Arched marigold-framed ofrenda with 3-tier altar and papel picado fringe."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2E1B")
MARIGOLD = ("plastic", "#F58A14")
DARK_FRINGE = ("fabric", "#22252A")
CANDLE = ("light", "#FFE28A")


def build():
    parts = []
    # 3-tier walnut altar seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_1", 1450, 720, 240), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_2", 1120, 540, 240), *WALNUT), y=60, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("altar_tier_3", 780, 380, 240), *WALNUT), y=120, z=480))

    # Thick orange cempasuchil floral hoop arch (1450 x 140 x 2150)
    with s3d.facets(12):
        arch_outer = s3d.at(
            s3d.material(s3d.torus("marigold_arch_outer", 1220, 140), *MARIGOLD),
            y=160, z=1540, rx=90,
        )
        parts.append(arch_outer)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"marigold_pillar_{sx}", 140, 1020), *MARIGOLD), x=sx * 610, y=160, z=520))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{sx}", 48, 220), *CANDLE), x=sx * 240, y=60, z=720))

    # Dark papel picado fringe across arch
    parts.append(s3d.at(s3d.material(s3d.box("papel_picado_fringe", 1180, 24, 160), *DARK_FRINGE), y=160, z=1990))

    return s3d.assembly("wf_ddlm_ofrenda_marigold_arch", *parts)
