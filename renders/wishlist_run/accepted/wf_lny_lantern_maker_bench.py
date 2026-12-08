"""Craftsman lantern-maker workbench with bamboo hoops, glue pot, and silk bolts."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
BAMBOO = ("oak", "#C9A468")
RED_SILK = ("fabric", "#B82A2A")
IRON = ("steel", "#3A3E44")
CERAMIC = ("ceramic", "#E8E2D4")

WIDTH = 1300
DEPTH = 680
HEIGHT = 950


def build():
    parts = []
    # Four trestle legs seated at z=0
    for sx in (-580, 580):
        for sy in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"trestle_leg_{sx}_{sy}", 64, 64, 820), *PINE), x=sx, y=sy, z=0))

    # Cross stretcher bar
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_bar", 1160, 48, 48), *PINE), y=0, z=240))

    # Thick pine tabletop (z=820..870)
    top = s3d.at(s3d.material(s3d.box("pine_tabletop", WIDTH, DEPTH, 50), *PINE), z=820)
    parts.append(top)

    # Bamboo hoop jigs & half-built lantern frame on top (z=870..950)
    with s3d.facets(8):
        for hx in (-420, -280):
            parts.append(s3d.at(s3d.material(s3d.torus(f"bamboo_hoop_{hx}", 140, 16), *BAMBOO), x=hx, y=80, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_frame_base", 150, 16), *BAMBOO), x=340, y=40, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_frame_top", 150, 16), *BAMBOO), x=340, y=40, z=934))
        for rx in (-65, 65):
            for ry in (-65, 65):
                parts.append(s3d.at(s3d.material(s3d.box(f"lantern_rib_{rx}_{ry}", 12, 12, 64), *BAMBOO), x=340 + rx, y=40 + ry, z=886))

    # Glue pot
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("glue_pot", 110, 70), *CERAMIC), x=-80, y=-160, z=870))

    # Red silk bolts
    parts.append(s3d.at(s3d.material(s3d.box("silk_bolt_1", 320, 110, 44), *RED_SILK), x=120, y=-180, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("silk_bolt_2", 300, 100, 36), *RED_SILK), x=130, y=-170, z=914))

    return s3d.assembly("wf_lny_lantern_maker_bench", *parts)
