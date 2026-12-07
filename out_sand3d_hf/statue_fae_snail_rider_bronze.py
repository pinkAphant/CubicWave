"""Playful folklore bronze snail-and-sprite garden monument (960x1420x1540 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#969A9B")
MOSS = ("moss", "#4E7A3E")
COPPER = ("copper", "#6E452A")
BRASS = ("brass", "#D6A84C")
LIGHT = ("light", "#FFCC55")


def build():
    parts = []

    # Elongated chamfered moss-trimmed concrete plinth (960 x 1420 x 420 mm)
    plinth = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("concrete_plinth", 960, 1420, 360), 120), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    moss_top = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("moss_trim", 860, 1320, 70), 100), *MOSS),
        x=0,
        y=0,
        z=354,
    )
    parts.extend([plinth, moss_top])

    # Oversized chunky faceted copper/brass snail (z = 420 .. 1180)
    snail_body = s3d.at(
        s3d.material(s3d.box("snail_body", 420, 1140, 260), *COPPER),
        x=0,
        y=-20,
        z=420,
    )
    snail_head = s3d.at(
        s3d.material(s3d.box("snail_head", 280, 260, 240), *COPPER),
        x=0,
        y=-520,
        z=520,
    )
    parts.extend([snail_body, snail_head])

    # Eye stalks
    for sx in (-1, 1):
        stalk = s3d.at(
            s3d.material(s3d.box(f"eye_stalk_{sx}", 40, 40, 220), *COPPER),
            x=sx * 95,
            y=-580,
            z=720,
            rx=22,
        )
        eye = s3d.at(
            s3d.material(s3d.box(f"snail_eye_{sx}", 68, 68, 68), *BRASS),
            x=sx * 95,
            y=-650,
            z=910,
        )
        parts.extend([stalk, eye])

    # 8-facet conical spiral shell on snail back
    with s3d.facets(8):
        shell_outer = s3d.at(
            s3d.material(s3d.cylinder("snail_shell_main", 680, 440), *BRASS),
            x=-220,
            y=140,
            z=820,
            ry=90,
        )
        shell_spiral = s3d.at(
            s3d.material(s3d.cone("snail_shell_cone", 420, 200, d2=120), *COPPER),
            x=210,
            y=140,
            z=820,
            ry=90,
        )
        parts.extend([shell_outer, shell_spiral])

    # Tiny hooded brass sprite riding behind the neck holding an acorn lantern to z=1540
    sprite_cloak = s3d.at(
        s3d.material(s3d.cone("sprite_cloak", 240, 420, d2=110), *BRASS),
        x=0,
        y=-260,
        z=680,
    )
    sprite_hood = s3d.at(
        s3d.material(s3d.cone("sprite_hood", 160, 180, d2=40), *BRASS),
        x=0,
        y=-260,
        z=1080,
    )
    sprite_arm = s3d.at(
        s3d.material(s3d.box("sprite_arm", 64, 64, 420), *BRASS),
        x=48,
        y=-290,
        z=1020,
        rx=28,
    )
    with s3d.facets(8):
        lantern = s3d.at(
            s3d.material(s3d.sphere("acorn_lantern", 130), *LIGHT),
            x=90,
            y=-470,
            z=1395,
        )
        lantern_cap = s3d.at(
            s3d.material(s3d.cone("acorn_cap", 145, 70), *COPPER),
            x=90,
            y=-470,
            z=1470,
        )
        parts.extend([sprite_cloak, sprite_hood, sprite_arm, lantern, lantern_cap])

    return s3d.assembly("statue_fae_snail_rider_bronze", *parts)
