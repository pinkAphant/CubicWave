"""Fantasy mango-wood treasure chest with brass corner bands, carved mango medallion, and articulated domed lid revealing golden ingots."""
import sand3d as s3d

W, D, BASE_H = 680, 420, 280
WALL_T = 28

WALNUT = ("walnut", "#5E3A20")
MANGO = ("painted_metal", "#F5A623")
BRASS = ("brass", "#D8A84E")
LEAF = ("leaf", "#2E7D4F")
GOLD = ("glossy_plastic", "#FFC93C")


def build():
    parts = []
    # Hollow chest base seated at z = 0
    chest_base = s3d.box("chest_base_body", W, D, BASE_H)
    chest_cav = s3d.at(
        s3d.box("chest_base_cavity", W - 2 * WALL_T, D - 2 * WALL_T, BASE_H - WALL_T),
        z=WALL_T,
    )
    chest_base = s3d.cut(chest_base, chest_cav)
    s3d.material(chest_base, *WALNUT)
    s3d.at(chest_base, z=0)
    parts.append(chest_base)

    # Brass corner strapping & front lockplate
    for tag, sx in (("l", -W // 2 + 24), ("r", W // 2 - 24)):
        strap = s3d.at(
            s3d.material(s3d.box(f"brass_strap_{tag}", 36, D + 16, BASE_H - 12), *BRASS),
            x=sx, z=6,
        )
        parts.append(strap)

    lockplate = s3d.at(
        s3d.material(s3d.box("brass_lockplate", 90, 18, 100), *BRASS),
        y=-D // 2 - 9, z=BASE_H - 110,
    )
    parts.append(lockplate)

    # Golden mango-gem treasure ingots resting inside chest
    with s3d.facets(10):
        for i, (gx, gy, gz) in enumerate((
            (-160, -40, WALL_T),
            (0, -60, WALL_T),
            (150, -30, WALL_T),
            (-80, 60, WALL_T),
            (90, 70, WALL_T),
        )):
            ingot = s3d.at(
                s3d.material(s3d.sphere(f"golden_mango_gem_{i}", 110), *GOLD),
                x=gx, y=gy, z=gz,
            )
            parts.append(ingot)

    # Articulated domed lid hinged along +Y rear edge (offset brass bands >=4mm from rim planes)
    lid_shell = s3d.at(
        s3d.material(s3d.box("chest_lid_rim", W + 12, D + 12, 70), *WALNUT),
        z=BASE_H,
    )
    lid_crown = s3d.at(
        s3d.material(s3d.wedge("chest_lid_crown", W + 12, D + 12, 90, top=180), *MANGO),
        z=BASE_H + 70,
    )
    lid_band_l = s3d.at(
        s3d.material(s3d.box("lid_brass_band_l", 36, D + 24, 62), *BRASS),
        x=-W // 2 + 24, z=BASE_H + 4,
    )
    lid_band_r = s3d.at(
        s3d.material(s3d.box("lid_brass_band_r", 36, D + 24, 62), *BRASS),
        x=W // 2 - 24, z=BASE_H + 4,
    )
    medallion = s3d.at(
        s3d.material(s3d.box("lid_mango_medallion", 110, 18, 56), *LEAF),
        y=-D // 2 - 15, z=BASE_H + 10,
    )
    lid_grp = s3d.group("chest_lid_group", lid_shell, lid_crown, lid_band_l, lid_band_r, medallion)
    s3d.joint(
        "chest_lid_hinge",
        lid_grp,
        on=s3d.bbox(chest_base, "+Y+Z"),
        kind="revolute",
        axis="-X",
        range=(0, 100),
    )
    parts.append(lid_grp)

    return s3d.assembly("mng_treasure_chest_mango", *parts)
