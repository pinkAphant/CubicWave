"""Rust C12 forest skin workbench t3 seated at z=0: olive drab and dark oak tier-3 industrial workbench with vise, pegboard back, and overhead lamp.

Path: workbench/c12_forest_workbench_t3
Size: 1600x750x1600mm.
"""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
OLIVE = ("painted_metal", "#4B5D36")
STEEL = ("steel", "#3A3F45")
LAMP = ("light", "#FFD27A")

W, D, H = 1600, 750, 1600
BENCH_H = 900


def build():
    parts = []
    # Four corner legs 70x70x820 at z=0..820
    for i, (lx, ly) in enumerate(((-735, -305), (735, -305), (-735, 305), (735, 305))):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 70, 70, 820), *OLIVE), x=lx, y=ly, z=0))
    # Lower shelf 1400x600x40 at z=200..240
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1400, 600, 40), *OAK), z=200))
    # Thick oak worktop 1600x750x80 at z=820..900
    parts.append(s3d.at(s3d.material(s3d.box("worktop", W, D, 80), *OAK), z=820))
    # Rear pegboard 1500x40x700 at z=900..1600
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1500, 40, 700), *OLIVE), y=355, z=900))
    # Twin vise jaws 120x120x120 at z=900..1020 (front-left)
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 120, 120, 120), *STEEL), x=-620, y=-240, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 120, 120, 120), *STEEL), x=-620, y=-100, z=900))
    # Overhead lamp arm + shade reaching z=1600
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 40, 40, 560), *STEEL), x=620, y=305, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_shade", 220, 220, 140), *LAMP), x=560, y=200, z=1460))
    return s3d.assembly("c12_forest_workbench_t3", *parts)
