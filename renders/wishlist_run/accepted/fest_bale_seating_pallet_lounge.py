"""Metric 1400x820x540 mm festival pallet-wood & blanket chill lounge bench seated at z=0: stacked oak shipping pallets topped with velvet serape throw cushions and an oak crate side table."""
import sand3d as s3d

OAK = ("oak", "#a47647")
OAK_DARK = ("oak", "#7a4e2d")
SERAPE = ("velvet", "#ea580c")
SERAPE_ALT = ("velvet", "#f59e0b")


def build():
    parts = []
    # Two stacked shipping pallets forming the 1400x820x220 base
    for i, pz in enumerate((0, 110)):
        for j, sy in enumerate((-360, 0, 360)):
            parts.append(s3d.at(s3d.material(s3d.box(f"pallet_slat_{i}_{j}", 1400, 100, 22), *OAK), y=sy, z=pz))
        for j, sx in enumerate((-650, 0, 650)):
            parts.append(s3d.at(s3d.material(s3d.box(f"pallet_runner_{i}_{j}", 90, 820, 88), *OAK_DARK), x=sx, z=pz + 22))

    # Velvet serape throw cushions on top
    for i, cx in enumerate((-420, 0, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"serape_cushion_{i}", 400, 720, 100), *(SERAPE if i % 2 == 0 else SERAPE_ALT)), x=cx, z=220))

    # Oak crate side table at the right end
    parts.append(s3d.at(s3d.material(s3d.box("crate_table", 300, 300, 320), *OAK_DARK), x=550, y=260, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("crate_table_top", 320, 320, 30), *OAK), x=550, y=260, z=510))
    return s3d.assembly("fest_bale_seating_pallet_lounge", *parts)
