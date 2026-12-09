"""Rust C12 toxic skin locker seated at z=0: acid green and corroded iron triple-bay gear locker."""
import sand3d as s3d

GREEN = ("painted_metal", "#65C728")
IRON = ("steel", "#4A4E52")
DARK = ("painted_metal", "#2E3236")
LOCK = ("brushed_steel", "#9AA0A6")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # triple-bay carcass: 1100 x 500 x 1950
    p.append(_b("locker_back", 1100, 40, 1950, IRON, y=230))
    p.append(_b("locker_side_l", 40, 500, 1950, IRON, x=-530))
    p.append(_b("locker_side_r", 40, 500, 1950, IRON, x=530))
    p.append(_b("locker_top", 1100, 500, 40, IRON, z=1910))
    p.append(_b("locker_bottom", 1100, 500, 40, IRON, z=0))
    # three bay dividers
    for i, dx in enumerate((-183, 183)):
        p.append(_b(f"bay_divider_{i}", 30, 460, 1870, IRON, x=dx, z=40))
    # three doors with louvered vents and padlock clasps
    for i, dx in enumerate((-366, 0, 366)):
        p.append(_b(f"locker_door_{i}", 340, 30, 1860, GREEN, x=dx, y=-235, z=45))
        for j in range(4):
            p.append(_b(f"louver_{i}_{j}", 260, 14, 24, DARK,
                        x=dx, y=-252, z=1500 - j * 60))
        p.append(_b(f"handle_{i}", 24, 24, 120, LOCK, x=dx + 120, y=-256, z=950))
        p.append(_b(f"padlock_{i}", 60, 30, 70, LOCK, x=dx + 120, y=-256, z=800))
    # hazard stripe band across the doors
    p.append(_b("hazard_band", 1060, 12, 90, ("painted_metal", "#E8C21A"),
                y=-252, z=1000))
    return s3d.assembly("c12_toxic_locker", *p)
