"""skyline_tower_6x6 — 6000 x 6000 x 18000 low-poly stepped background skyline tower."""
import sand3d as s3d

W, D, H = 6000, 6000, 18000
CONCRETE = ("concrete", "#71767d")
GLASS_BAND = ("glass", "#60a5fa")
SPIRE = ("steel", "#94a3b8")

PIECE_META = {"no_collider": ["win_b_0"]}


def build():
    base = s3d.at(s3d.box("tier_base", W - 40, D - 40, 7200), z=0)
    mid = s3d.at(s3d.box("tier_mid", 4800, 4800, 6400), z=7200)
    crown = s3d.at(s3d.box("tier_crown", 3200, 3200, 2600), z=13600)
    body = s3d.material(s3d.join(base, mid, crown), *CONCRETE)

    # Recessed/proud horizontal ribbon window bands (total outer X,Y = 6000 x 6000)
    bands = [
        s3d.at(s3d.box(f"win_b_{i}", W, D, 650), z=1400 + i * 1600)
        for i in range(4)
    ] + [
        s3d.at(s3d.box(f"win_m_{i}", 4840, 4840, 600), z=8100 + i * 1550)
        for i in range(4)
    ]
    windows = s3d.material(s3d.join(bands[0], *bands[1:]), *GLASS_BAND)

    spire = s3d.material(s3d.at(s3d.box("spire_mast", 420, 420, 1800), z=16200), *SPIRE)
    return s3d.group("skyline_tower_6x6", body, windows, spire)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skyline_tower_6x6.glb")
