"""Festive crimson-lacquered winter sleigh with twin brass runners, slatted walnut deck, velvet bench, and front lantern post."""
import sand3d as s3d

BRASS = ("brass", "#D6A84C")
CRIMSON = ("painted_metal", "#9C1C30")
WALNUT = ("walnut", "#5B3622")
VELVET = ("velvet", "#7A1526")
LIGHT = ("light", "#FFCB57")


def build():
    parts = []
    # Twin brass sleigh runners at x=-320, 320, z=0..36
    for rx in (-320, 320):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"sled_runner_{rx}", 30, 1360, 36), *BRASS),
                x=rx,
                y=0,
                z=0,
            )
        )
        # Front curved prow tips rising from runners (w=40 for >=4mm offset)
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"runner_prow_{rx}", 40, 180, 160), *BRASS),
                x=rx,
                y=-620,
                z=36,
                rx=-28,
            )
        )
        # Four vertical runner stanchions per side at z=36..196
        for sy in (-380, 360):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"runner_stanchion_{rx}_{sy}", 34, 44, 160), *BRASS),
                    x=rx,
                    y=sy,
                    z=36,
                )
            )

    # Walnut deck frame at z=196..236
    parts.append(
        s3d.at(
            s3d.material(s3d.box("sled_deck_floor", 720, 1080, 40), *WALNUT),
            y=-10,
            z=196,
        )
    )

    # Crimson side panels at z=236..496
    for sx in (-330, 330):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"sled_side_wall_{sx}", 36, 980, 260), *CRIMSON),
                x=sx,
                y=20,
                z=236,
            )
        )

    # Crimson front dashboard & rear backrest at z=236..620
    parts.append(
        s3d.at(
            s3d.material(s3d.box("sled_front_dash", 640, 36, 300), *CRIMSON),
            y=-450,
            z=236,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("sled_backrest", 640, 44, 420), *CRIMSON),
            y=490,
            z=236,
        )
    )

    # Plush velvet bench cushion inside sleigh at z=236..376
    parts.append(
        s3d.at(
            s3d.material(s3d.box("sled_velvet_seat", 580, 420, 140), *VELVET),
            y=230,
            z=236,
        )
    )

    # Front brass lantern post and glowing amber lantern at z=536..780
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("lantern_stem", 24, 120), *BRASS),
                x=-240,
                y=-450,
                z=536,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("lantern_globe", 76, 90), *LIGHT),
                x=-240,
                y=-450,
                z=656,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cone("lantern_cap", 96, 40), *BRASS),
                x=-240,
                y=-450,
                z=746,
            )
        )

    return s3d.assembly("pom_holiday_cracker_sled", *parts)
