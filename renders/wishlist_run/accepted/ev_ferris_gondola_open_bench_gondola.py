"""Open bench ferris gondola with A-frame hanger, oak slats, lap bar, and canopy."""
import sand3d as s3d

STEEL = ("steel", "#d8382c")
OAK = ("oak", "#9e6c3c")
DARK = ("painted_metal", "#23282d")
CANOPY = ("fabric", "#f2b705")

W, D, H = 1450, 1250, 1850


def build():
    parts = []
    # Tubular steel A-frame hanger yoke (z=1050..1850)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_post_{sx}", 48, 48, 800), *STEEL), x=sx * 600, z=1050))
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_{sx}", 48, 48, 420), *STEEL), x=sx * 420, z=1420, ry=-sx * 32))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_crossbar", 1248, 48, 48), *STEEL), z=1802))

    # Slatted oak bench tub (z=0..1050)
    parts.append(s3d.at(s3d.material(s3d.box("bench_floor", W, D, 60), *OAK), z=0))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_side_{sx}", 50, D, 990), *OAK), x=sx * (W // 2 - 25), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bench_back", W - 100, 50, 990), *OAK), y=D // 2 - 25, z=60))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{i}", W - 100, 30, 120), *OAK), y=D // 2 - 65, z=200 + i * 220))

    # Safety lap bar
    parts.append(s3d.at(s3d.material(s3d.box("lap_bar", W - 100, 40, 40), *DARK), y=-D // 2 + 120, z=520))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"lap_post_{sx}", 30, 30, 460), *DARK), x=sx * 560, y=-D // 2 + 120, z=60))

    # Overhead sun canopy
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", W, D, 60), *CANOPY), z=H - 60))
    return s3d.assembly("ev_ferris_gondola_open_bench_gondola", *parts)
