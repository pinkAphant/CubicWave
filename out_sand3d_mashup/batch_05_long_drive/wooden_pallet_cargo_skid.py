"""Rough-sawn desert cargo skid with 2 heavy bevelled pine runners and 6 deck planks (1400x920x135 mm)."""
import sand3d as s3d

PINE = ("pine", "#987952")
BAND = ("steel", "#3A3E42")


def build():
    parts = []
    for sy in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_run_{sy}", 1400, 110, 105), *PINE), y=sy, z=0))
    for i in range(6):
        sx = -575 + i * 230
        parts.append(s3d.at(s3d.material(s3d.box(f"plank_{i}", 180, 920, 30), *PINE), x=sx, z=105))
    # Steel banding straps wrapped around skid
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"band_{sx}", 24, 930, 8), *BAND), x=sx, z=135))
    asm = s3d.assembly("wooden_pallet_cargo_skid", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
