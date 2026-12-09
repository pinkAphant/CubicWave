"""Rustic live-edge wood pie stand with three bark-rimmed oak tiers and mini tarts."""
import sand3d as s3d

OAK = ("oak", "#8A5E38")
BARK = ("bark", "#5A3E28")
TART = ("ceramic", "#C86824")

WIDTH = 400
DEPTH = 400


def build():
    parts = []
    with s3d.facets(10):
        # Bottom tier at z=0
        bottom_slab = s3d.at(
            s3d.material(s3d.cylinder("oak_slab_bottom", 400, 24), *OAK),
            x=0,
            y=0,
            z=0,
        )
        # Bark log spacers connecting tiers
        for i, (sx, sy) in enumerate(((-110, -110), (110, -110), (-110, 110), (110, 110))):
            spacer = s3d.at(
                s3d.material(s3d.cylinder(f"bark_spacer_{i}", 36, 140), *BARK),
                x=sx,
                y=sy,
                z=24,
            )
            parts.append(spacer)

        mid_slab = s3d.at(
            s3d.material(s3d.cylinder("oak_slab_mid", 280, 24), *OAK),
            x=0,
            y=0,
            z=164,
        )
        for i, (sx, sy) in enumerate(((-70, -70), (70, -70), (-70, 70), (70, 70))):
            spacer = s3d.at(
                s3d.material(s3d.cylinder(f"bark_spacer_top_{i}", 32, 140), *BARK),
                x=sx,
                y=sy,
                z=188,
            )
            parts.append(spacer)

        top_slab = s3d.at(
            s3d.material(s3d.cylinder("oak_slab_top", 180, 24), *OAK),
            x=0,
            y=0,
            z=328,
        )
        parts.extend([bottom_slab, mid_slab, top_slab])

        # Mini tarts on top tier
        for i, (tx, ty) in enumerate(((-42, -42), (42, -42), (-42, 42), (42, 42))):
            tart = s3d.at(
                s3d.material(s3d.cylinder(f"mini_tart_{i}", 56, 32), *TART),
                x=tx,
                y=ty,
                z=352,
            )
            parts.append(tart)

    return s3d.assembly("sd_pie_tiered_stand_rustic_wood_slice_tower", *parts)
