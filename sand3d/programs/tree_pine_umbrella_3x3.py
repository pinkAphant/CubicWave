"""tree_pine_umbrella_3x3 — PSX/N64/Dreamcast Umbrella-Trick Pine Tree (3000 x 3000 x 6000 mm).

Tapered 12-gon timber trunk (d = 700 mm at z = 0 rising to z = 5200 mm, bark #5c4028)
with 4 flared root toes at z = 0, crowned by 4 stacked 12-gon Umbrella / Parasol
foliage cones (z = 1400..6000). Each tier is a faceted 12-gon cone with an underside
s3d.cut hollow pocket so looking up from underneath reveals a dark concave umbrella
canopy. Lower tier spans exact 3000 x 3000 mm, stepping up through deep pine #1e4d3b,
mid forest #2d6a4f, and sunlit top needle crown #40916c reaching exact z = 6000 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 6000
BARK = ("pine", "#5c4028")
PINE_DEEP = ("pine", "#1e4d3b")
PINE_MID = ("pine", "#2d6a4f")
PINE_TOP = ("pine", "#40916c")

PIECE_META = {
    "colliderMode": "box",
}


def _umbrella_tier(name, d_bot, d_top, z_bot, z_top, d_cut_bot, d_cut_top, z_cut_top, mat):
    outer = s3d.loft(
        name,
        s3d.at(s3d.polygon(12, d_bot), z=z_bot),
        s3d.at(s3d.polygon(12, d_top), z=z_top),
    )
    cavity = s3d.loft(
        f"{name}_void",
        s3d.at(s3d.polygon(12, d_cut_bot), z=z_bot - 40),
        s3d.at(s3d.polygon(12, d_cut_top), z=z_cut_top),
    )
    return s3d.material(s3d.cut(outer, cavity), *mat)


def build():
    # Tapered 12-gon timber trunk (d = 700 at z = 0, rising to d = 320 at z = 5200)
    trunk = s3d.loft(
        "trunk",
        s3d.at(s3d.polygon(12, 700), z=0),
        s3d.at(s3d.polygon(12, 320), z=5200),
    )
    # 4 flared root toes at z = 0
    for angle in (0, 90, 180, 270):
        toe = s3d.loft(
            "root_toe",
            s3d.at(s3d.rect(960, 220), z=0),
            s3d.at(s3d.rect(480, 140), z=520),
        )
        trunk = s3d.join(trunk, s3d.at(toe, rz=angle))
    s3d.material(trunk, *BARK)

    # 4 stacked 12-gon Umbrella / Parasol foliage cones (z = 1400..6000)
    tier_1 = _umbrella_tier(
        "canopy_tier_1",
        d_bot=3000, d_top=960, z_bot=1400, z_top=2800,
        d_cut_bot=2560, d_cut_top=860, z_cut_top=2400,
        mat=PINE_DEEP,
    )
    tier_2 = _umbrella_tier(
        "canopy_tier_2",
        d_bot=2500, d_top=780, z_bot=2500, z_top=3900,
        d_cut_bot=2100, d_cut_top=680, z_cut_top=3500,
        mat=PINE_MID,
    )
    tier_3 = _umbrella_tier(
        "canopy_tier_3",
        d_bot=1900, d_top=520, z_bot=3600, z_top=4950,
        d_cut_bot=1540, d_cut_top=440, z_cut_top=4550,
        mat=PINE_MID,
    )
    tier_4 = _umbrella_tier(
        "canopy_tier_4",
        d_bot=1250, d_top=60, z_bot=4650, z_top=6000,
        d_cut_bot=940, d_cut_top=220, z_cut_top=5500,
        mat=PINE_TOP,
    )

    return s3d.assembly("tree_pine_umbrella_3x3", trunk, tier_1, tier_2, tier_3, tier_4)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tree_pine_umbrella_3x3.glb")
