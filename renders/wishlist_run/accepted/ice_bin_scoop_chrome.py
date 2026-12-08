"""Insulated brushed-steel countertop ice bin with sliding lid and resting scoop."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
ALU = ("aluminium", "#B8C0C8")
ICE = ("snow", "#F4FAFC")

WIDTH = 320
DEPTH = 240
HEIGHT = 168


def build():
    parts = []
    # Hollowed brushed-steel ice bin (320 x 240 x 140)
    outer_bin = s3d.at(s3d.material(s3d.box("ice_bin_outer", WIDTH, DEPTH, 140), *STEEL), z=0)
    inner_cut = s3d.at(s3d.box("ice_bin_cavity", WIDTH - 24, DEPTH - 24, 124), z=16)
    ice_bin = s3d.cut(outer_bin, inner_cut)
    parts.append(ice_bin)

    # Sliding lid seated on top at z=140..152
    lid = s3d.at(s3d.material(s3d.box("sliding_lid", WIDTH, DEPTH, 12), *STEEL), z=140)
    lid_pull = s3d.at(s3d.material(s3d.box("lid_pull_tab", 60, 24, 10), *ALU), x=100, y=-90, z=152)
    parts.extend([lid, lid_pull])

    # Resting aluminium ice scoop on top of lid (z=152..168)
    scoop_cup = s3d.at(s3d.material(s3d.box("scoop_cup", 76, 76, 16), *ALU), x=-80, y=20, z=152)
    scoop_ice = s3d.at(s3d.material(s3d.box("scoop_ice_mound", 56, 56, 10), *ICE), x=-80, y=20, z=158)
    scoop_handle = s3d.at(s3d.material(s3d.box("scoop_handle", 24, 110, 10), *ALU), x=-80, y=-60, z=152)
    parts.extend([scoop_cup, scoop_ice, scoop_handle])

    return s3d.assembly("ice_bin_scoop_chrome", *parts)
