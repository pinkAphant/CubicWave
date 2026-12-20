"""Boutique walnut cheeked rotary club mixer with analog VU meters."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
ALU = ("aluminium", "#C0C8D0")
VU_GLOW = ("light", "#FFAA2B")
DARK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Base chassis seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("mixer_chassis", 340, 240, 36), *DARK), z=0))
    # Left & right walnut cheeks (340 mm total width)
    parts.append(s3d.at(s3d.material(s3d.box("walnut_cheek_l", 28, 240, 82), *WALNUT), x=-156, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_cheek_r", 28, 240, 82), *WALNUT), x=156, z=36))
    # Top aluminium faceplate
    parts.append(s3d.at(s3d.material(s3d.box("alu_faceplate", 284, 230, 16), *ALU), z=102))
    # Twin glowing amber VU meters
    with s3d.facets(8):
        for side, mx in (("left", -76), ("right", 76)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vu_meter_{side}", 68, 14), *VU_GLOW), x=mx, y=42, z=118))
        # Four machined aluminium pot knobs
        for i, kx in enumerate((-96, -32, 32, 96)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pot_knob_{i}", 34, 26), *ALU), x=kx, y=-56, z=118))
    return s3d.assembly("dj_rotary_mixer_wood", *parts)
