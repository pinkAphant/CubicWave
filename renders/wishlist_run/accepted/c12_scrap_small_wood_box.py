"""Rusted sheet-metal and welded rebar compact stash crate with hinged lid."""
import sand3d as s3d

RUST = ("steel", "#7A4326")
REBAR = ("steel", "#3D3F42")
LOCK = ("brushed_steel", "#8C9298")

W, D, H = 350, 380, 550


def build():
    parts = []
    # Welded rebar corner posts (350 x 380 x 550)
    for sx in (-160, 160):
        for sy in (-175, 175):
            parts.append(s3d.at(s3d.material(s3d.box(f"rebar_post_{sx}_{sy}", 30, 30, 550), *REBAR), x=sx, y=sy, z=0))

    # Slatted sides (300 x 380 x 480)
    for sy in (-175, 175):
        for bz in (40, 180, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"slat_f_{sy}_{bz}", 300, 20, 60), *RUST), y=sy, z=bz))
    for sx in (-160, 160):
        for bz in (40, 180, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"slat_s_{sx}_{bz}", 20, 320, 60), *RUST), x=sx, z=bz))

    # Hinged lid (350 x 380 x 70)
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 350, 380, 70), *RUST), z=480))
    # Padlock hasp (30 x 20 x 80)
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 30, 20, 80), *LOCK), y=-190, z=440))

    return s3d.assembly("c12_scrap_small_wood_box", *parts)
