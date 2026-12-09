"""Rust C12 neon skin locker seated at z=0: matte black with glowing cyan and magenta trim."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
STEEL = ("brushed_steel", "#B8C2CC")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # triple-bay locker carcass 1500 x 500 x 1900
    p.append(_b("locker_carcass", 1500, 500, 1900, BLACK, z=0))
    # glowing cyan top trim band
    p.append(_b("cyan_top_trim", 1500, 500, 60, CYAN, z=1840))
    # three door fronts with louvered vents and padlock clasps
    for i in range(3):
        dx = -500 + i * 500
        p.append(_b(f"door_{i}", 460, 20, 1700, BLACK, x=dx, y=-260, z=80))
        for j in range(4):
            p.append(_b(f"louver_{i}_{j}", 380, 12, 24, STEEL,
                        x=dx, y=-272, z=1200 + j * 60))
        p.append(_b(f"clasp_{i}", 60, 30, 90, MAGENTA, x=dx + 170, y=-275, z=900))
    # magenta side accent strips
    p.append(_b("magenta_side_l", 20, 500, 1780, MAGENTA, x=-760, z=0))
    p.append(_b("magenta_side_r", 20, 500, 1780, MAGENTA, x=760, z=0))
    return s3d.assembly("c12_neon_locker", *p)
