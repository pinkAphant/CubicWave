"""Insulated brushed-steel countertop ice bin with sliding lid and ice scoop."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
ALU = ("aluminium", "#B8C0C8")
ICE = ("snow", "#F4FAFF")


def build():
    parts = []
    # Hollowed insulated ice bin (320 x 240 x 152)
    outer_bin = s3d.at(s3d.material(s3d.box("ice_bin_outer", 320, 240, 152), *STEEL), z=0)
    inner_cut = s3d.at(s3d.box("ice_bin_cavity", 296, 216, 140), z=16)
    parts.append(s3d.cut(outer_bin, inner_cut))

    # Sliding lid seated on top rim at z=152..164
    lid = s3d.at(s3d.material(s3d.box("sliding_lid", 312, 232, 12), *STEEL), z=152)
    lid_pull = s3d.at(s3d.material(s3d.box("lid_pull_tab", 64, 24, 10), *ALU), x=96, y=-80, z=158)
    parts.extend([lid, lid_pull])

    # Resting aluminium ice scoop on top of lid
    scoop_cup = s3d.at(s3d.material(s3d.box("scoop_cup", 72, 72, 36), *ALU), x=-96, y=24, z=164)
    scoop_handle = s3d.at(s3d.material(s3d.box("scoop_handle", 24, 110, 12), *ALU), x=-96, y=-50, z=180)
    ice_mound = s3d.at(s3d.material(s3d.box("scoop_ice", 56, 56, 16), *ICE), x=-96, y=24, z=194)
    parts.extend([scoop_cup, scoop_handle, ice_mound])

    return s3d.assembly("ice_bin_scoop_chrome", *parts)
