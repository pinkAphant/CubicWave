"""Festive holiday courtyard mango pinata stand with wooden archway gallows, tiered fringed mango pinata, and resting bat."""
import sand3d as s3d

POST_H = 1980

PINE = ("pine", "#C69C53")
MANGO = ("glossy_plastic", "#F5A623")
CORAL = ("painted_metal", "#E5593F")
LEAF = ("leaf", "#2E7D4F")
BRASS = ("brass", "#D8A84E")
TEAK = ("walnut", "#6E4222")


def build():
    parts = []
    # Heavy crossed wooden base feet seated at z = 0
    for tag, px in (("l", -520), ("r", 520)):
        foot = s3d.at(
            s3d.material(s3d.box(f"stand_foot_{tag}", 140, 680, 60), *TEAK),
            x=px, z=0,
        )
        post = s3d.at(
            s3d.material(s3d.box(f"arch_post_{tag}", 90, 90, POST_H), *PINE),
            x=px, z=60,
        )
        brace = s3d.at(
            s3d.material(s3d.box(f"post_brace_{tag}", 50, 240, 50), *PINE),
            x=px, y=-120, z=140, rx=45,
        )
        parts.extend([foot, post, brace])

    # Overhead crossbeam & hanging rod
    crossbeam = s3d.at(
        s3d.material(s3d.box("gallows_crossbeam", 1220, 100, 100), *PINE),
        z=POST_H + 60,
    )
    parts.append(crossbeam)

    with s3d.facets(10):
        hang_rod = s3d.at(
            s3d.material(s3d.cylinder("pinata_hang_rod", 18, 340), *BRASS),
            z=POST_H - 280,
        )
        # Tiered fringed mango-shaped pinata suspended from rod
        pinata_core = s3d.at(
            s3d.material(s3d.sphere("mango_pinata_core", 340), *MANGO),
            z=POST_H - 600,
        )
        fringe_top = s3d.at(
            s3d.material(s3d.torus("pinata_fringe_top", 280, 44), *CORAL),
            z=POST_H - 390,
        )
        fringe_bot = s3d.at(
            s3d.material(s3d.torus("pinata_fringe_bot", 280, 44), *LEAF),
            z=POST_H - 530,
        )
        pinata_leaf = s3d.at(
            s3d.material(s3d.box("pinata_crown_leaf", 90, 28, 70), *LEAF),
            x=60, z=POST_H - 300, ry=25,
        )
        parts.extend([hang_rod, pinata_core, fringe_top, fringe_bot, pinata_leaf])

        # Festive painted wooden pinata bat resting squarely on stand_foot_r
        bat_handle = s3d.at(
            s3d.material(s3d.cylinder("pinata_bat_handle", 34, 340), *TEAK),
            x=480, y=-120, z=54, ry=-18,
        )
        bat_barrel = s3d.at(
            s3d.material(s3d.cone("pinata_bat_barrel", 36, 480, d2=68), *CORAL),
            x=380, y=-120, z=354, ry=-18,
        )
        parts.extend([bat_handle, bat_barrel])

    return s3d.assembly("mng_holiday_mango_pinata_stand", *parts)
