"""Rustic live-edge wood pie stand with three bark-rimmed oak tiers and mini tarts."""
import sand3d as s3d

OAK = ("oak", "#8A5E38")
BARK = ("bark", "#5A3E28")
TART = ("ceramic", "#C86824")

WIDTH = 400
DEPTH = 400
HEIGHT = 460


def build():
    parts = []
    with s3d.facets(10):
        # Bottom tier (z=0..24)
        base_tier = s3d.at(
            s3d.material(s3d.cylinder("oak_tier_1", 400, 24), *OAK),
            x=0,
            y=0,
            z=0,
        )
        # Bark log spacers (z=24..224)
        for i, (sx, sy) in enumerate([(-110, -110), (110, -110), (-110, 110), (110, 110)]):
            log = s3d.at(
                s3d.material(s3d.cylinder(f"bark_spacer_{i}", 44, 200), *BARK),
                x=sx,
                y=sy,
                z=24,
            )
            parts.append(log)

        # Middle tier (z=224..248)
        mid_tier = s3d.at(
            s3d.material(s3d.cylinder("oak_tier_2", 300, 24), *OAK),
            x=0,
            y=0,
            z=224,
        )
        # Upper bark spacers (z=248..424)
        for i, (sx, sy) in enumerate([(-70, -70), (70, -70), (-70, 70), (70, 70)]):
            log = s3d.at(
                s3d.material(s3d.cylinder(f"bark_upper_{i}", 36, 176), *BARK),
                x=sx,
                y=sy,
                z=248,
            )
            parts.append(log)

        # Top tier (z=424..448)
        top_tier = s3d.at(
            s3d.material(s3d.cylinder("oak_tier_3", 200, 24), *OAK),
            x=0,
            y=0,
            z=424,
        )

        # Mini tarts on top tier (z=448..460)
        for i, (sx, sy) in enumerate([(-40, -40), (40, -40), (-40, 40), (40, 40)]):
            tart = s3d.at(
                s3d.material(s3d.cylinder(f"mini_tart_{i}", 44, 12), *TART),
                x=sx,
                y=sy,
                z=448,
            )
            parts.append(tart)

    return s3d.assembly(
        "sd_pie_tiered_stand_rustic_wood_slice_tower",
        base_tier,
        mid_tier,
        top_tier,
        *parts,
    )
