"""Compact 60L yellow steel axle-grease keg with bolt-clamp lid ring and side handles (395x395x595 mm)."""
import sand3d as s3d

KEG_YEL = ("painted_metal", "#C6982A")
STEEL = ("steel", "#4C5054")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.material(s3d.cylinder("keg_body", 380, 580), *KEG_YEL))
        parts.append(s3d.at(s3d.material(s3d.torus("clamp_ring", 390, 24), *STEEL), z=568))
        parts.append(s3d.at(s3d.material(s3d.torus("mid_rib", 386, 16), *KEG_YEL), z=290))
    for sx in (-198, 198):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sx}", 24, 96, 18), *STEEL), x=sx, z=430))
    asm = s3d.assembly("oil_drum_grease_keg_60l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
