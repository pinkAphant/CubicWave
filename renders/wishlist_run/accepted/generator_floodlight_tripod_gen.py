"""Compact portable generator with attached tripod floodlight mast seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#B82E26")
ALU = ("aluminium", "#9EA4AA")
LIGHT = ("light", "#FFF4CC")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Tubular-frame suitcase generator (820 x 420 x 560 at y=+200)
    parts.append(s3d.at(s3d.material(s3d.box("gen_body", 780, 380, 480), *RED), y=200, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("gen_top_bar", 820, 420, 40), *BLACK), y=200, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("gen_handle_l", 36, 36, 120), *BLACK), x=-340, y=200, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("gen_handle_r", 36, 36, 120), *BLACK), x=340, y=200, z=560))

    # Vertical aluminium mast rising to z=1850
    parts.append(s3d.at(s3d.material(s3d.box("mast_base", 140, 140, 60), *ALU), y=-220, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 56, 1790), *ALU), y=-220, z=60))

    # Twin LED floodheads at top
    parts.append(s3d.at(s3d.material(s3d.box("flood_head_l", 180, 60, 140), *BLACK), x=-110, y=-220, z=1710))
    parts.append(s3d.at(s3d.material(s3d.box("flood_lens_l", 150, 16, 110), *LIGHT), x=-110, y=-254, z=1725))
    parts.append(s3d.at(s3d.material(s3d.box("flood_head_r", 180, 60, 140), *BLACK), x=110, y=-220, z=1710))
    parts.append(s3d.at(s3d.material(s3d.box("flood_lens_r", 150, 16, 110), *LIGHT), x=110, y=-254, z=1725))

    return s3d.assembly("generator_floodlight_tripod_gen", *parts)
