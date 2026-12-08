"""Brushed steel dual-compartment gum and mint case with twin flip lids."""
import sand3d as s3d

WIDTH = 78
DEPTH = 52
HEIGHT = 18
STEEL = ("brushed_steel", "#9AA4B0")


def build():
    outer = s3d.box("dual_case_outer", 78, 52, 10)
    cavity = s3d.at(s3d.box("dual_case_cavity", 58, 32, 10), z=8)
    base = s3d.at(s3d.material(s3d.cut(outer, cavity), *STEEL), z=0)
    left_lid = s3d.at(s3d.material(s3d.box("gum_flip_lid", 34, 52, 8), *STEEL), x=-22, z=10)
    right_lid = s3d.at(s3d.material(s3d.box("mint_flip_lid", 34, 52, 8), *STEEL), x=22, z=10)
    return s3d.assembly("gum_mint_dual_case", base, left_lid, right_lid)
