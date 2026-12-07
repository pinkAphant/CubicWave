"""Rusted 90-degree small-block V8 engine block with twin angled cylinder banks and valley (580x520x420 mm)."""
import sand3d as s3d

CHEVY_ORG = ("painted_metal", "#A84624")
IRON = ("steel", "#52463E")
MACHINED = ("brushed_steel", "#A0A6AC")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("oil_sump", 520, 250, 95), *CHEVY_ORG))
    parts.append(s3d.at(s3d.material(s3d.box("crank_core", 540, 270, 110), *IRON), z=90))
    # Left & right 45-degree cylinder banks
    bank_l = s3d.material(s3d.box("bank_l", 510, 170, 195), *CHEVY_ORG)
    bank_r = s3d.material(s3d.box("bank_r", 510, 170, 195), *CHEVY_ORG)
    parts.append(s3d.at(bank_l, y=-115, z=165, rx=-45))
    parts.append(s3d.at(bank_r, y=115, z=165, rx=45))
    # Top intake valley plate & front pulleys
    parts.append(s3d.at(s3d.material(s3d.box("intake_valley", 470, 155, 36), *MACHINED), z=305))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_pulley", 145, 42), *IRON), x=-292, z=145, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_pump", 110, 48), *MACHINED), x=-295, z=270, ry=90))
    asm = s3d.assembly("engine_block_v8_smallblock", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
