"""Dahi Handi stacked clay-pot festival tripod seated at z=0: lashed pine bamboo A-frame suspending a garlanded ceramic butter pot."""
import sand3d as s3d

PINE = ("pine", "#A6894E")
CERAMIC = ("ceramic", "#B85A32")
MARIGOLD = ("light", "#F5A623")
ROPE = ("bark", "#6E4E30")


def build():
    parts = []
    # 4-legged bamboo A-frame tripod (780 x 780 x 1250)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 1250), *PINE), x=sx * 368, y=sy * 368, z=0, rx=-sy * 16, ry=sx * 16))
    # Cross beams & suspension rope
    parts.append(s3d.at(s3d.material(s3d.box("cross_beam_x", 620, 44, 44), *PINE), z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("cross_beam_y", 44, 620, 44), *PINE), z=1120))
    parts.append(s3d.at(s3d.material(s3d.cylinder("susp_rope", 20, 420), *ROPE), z=720))

    with s3d.facets(12):
        # Bulbous ceramic butter pot suspended at z=420..720
        parts.append(s3d.at(s3d.material(s3d.sphere("butter_pot", 320), *CERAMIC), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pot_neck", 160, 90), *CERAMIC), z=700))
        # Marigold garland ring around pot belly
        parts.append(s3d.at(s3d.material(s3d.torus("marigold_garland", 320, 44), *MARIGOLD), z=560))
    return s3d.assembly("wf_holi_clay_pot_pyramid", *parts)
