"""Boutique walnut cheeked rotary club mixer seated at z=0 with machined pot knobs and amber VU meters."""
import sand3d as s3d

WALNUT = ("walnut", "#6a482e")
ALU = ("aluminium", "#c0c8d0")
VU_AMBER = ("light", "#ffaa2b")
DARK = ("painted_metal", "#22252a")


def build():
    parts = []
    # Walnut side cheeks (340 x 360 x 118)
    for side, cx in [("left", -150), ("right", 150)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"walnut_cheek_{side}", 40, 360, 118), *WALNUT), x=cx, z=0))

    # Brushed aluminium mixer faceplate
    parts.append(s3d.at(s3d.material(s3d.box("alu_faceplate", 260, 340, 24), *ALU), x=0, z=0))

    # 4x4 rotary pot knobs (top at z=118)
    with s3d.facets(8):
        for i, kx in enumerate((-75, 0, 75)):
            for j, ky in enumerate((-110, -30, 50, 125)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pot_knob_{i}_{j}", 28, 94), *ALU), x=kx, y=ky, z=24))

    # Twin amber analog VU meters
    for side, mx in [("left", -65), ("right", 65)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"vu_meter_{side}", 96, 56, 12), *VU_AMBER), x=mx, y=-135, z=24))

    return s3d.assembly("dj_rotary_mixer_wood", *parts)
