"""ss_ceiling_hatch — 3000 x 3000 x 200 ceiling slab with an 800 x 800 hatch.

One 800 x 800 cut through the slab (tool 204 tall, overshoots both faces).
Slate hatch lid 780 x 20 x 780 sits recessed in the shaft at z 150..170; four
orange frame strips 40 x 20 x 20 line the shaft rim at z 0..20 pointing
inward (two 800 mm X strips at y +/-380, two 720 mm Y strips at x +/-380),
joined as hatch_frame.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    slab = s3d.material(s3d.box("ceiling_slab", 3000, 3000, 200), *CHALK, roughness=0.9)
    slab = s3d.cut(slab, s3d.at(s3d.box("hatch_cut", 800, 800, 204), z=-2))

    lid = s3d.material(s3d.at(s3d.box("hatch_lid", 780, 780, 20), z=150), *SLATE)

    frame = s3d.material(s3d.at(s3d.box("hatch_frame", 800, 40, 20), y=380), *ORANGE)
    frame = s3d.join(frame,
                     s3d.material(s3d.at(s3d.box("hatch_strip", 800, 40, 20), y=-380), *ORANGE))
    frame = s3d.join(frame,
                     s3d.material(s3d.at(s3d.box("hatch_strip", 40, 720, 20), x=380), *ORANGE))
    frame = s3d.join(frame,
                     s3d.material(s3d.at(s3d.box("hatch_strip", 40, 720, 20), x=-380), *ORANGE))

    return s3d.assembly("ss_ceiling_hatch", slab, lid, frame)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ceiling_hatch_3x3x0.2.glb")
