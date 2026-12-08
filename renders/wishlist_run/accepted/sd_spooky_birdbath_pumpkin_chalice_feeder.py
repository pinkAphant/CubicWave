"""Carved pumpkin chalice birdbath with vine-wrapped column and moss tufts."""
import sand3d as s3d

CONCRETE = ("concrete", "#686B6E")
PUMPKIN = ("plastic", "#E66C1E")
MOSS = ("moss", "#446234")
VINE = ("bark", "#3E522E")

WIDTH = 480
DEPTH = 480
HEIGHT = 840


def build():
    parts = []
    # Concrete base plinth seated at z=0
    with s3d.facets(12):
        plinth = s3d.at(
            s3d.material(s3d.cylinder("birdbath_plinth", 320, 80), *CONCRETE),
            x=0,
            y=0,
            z=0,
        )
        # Vine-wrapped column
        column = s3d.at(
            s3d.material(s3d.cylinder("birdbath_column", 110, 520), *CONCRETE),
            x=0,
            y=0,
            z=80,
        )
        # Carved pumpkin chalice bowl (hollowed with cut)
        bowl_outer = s3d.at(
            s3d.material(s3d.sphere("pumpkin_chalice_outer", 480), *PUMPKIN),
            x=0,
            y=0,
            z=600,
        )
        bowl_cut = s3d.at(
            s3d.sphere("pumpkin_chalice_cut", 400),
            x=0,
            y=0,
            z=660,
        )
        chalice = s3d.cut(bowl_outer, bowl_cut)
        parts.extend([plinth, column, chalice])

    # Moss base tufts & vine tendrils around column
    with s3d.facets(6):
        for i, (mx, my) in enumerate([(-110, -60), (110, 60), (0, 120), (60, -110)]):
            tuft = s3d.at(
                s3d.material(s3d.sphere(f"moss_tuft_{i}", 90), *MOSS),
                x=mx,
                y=my,
                z=60,
            )
            parts.append(tuft)

    vine = s3d.at(
        s3d.material(s3d.box("column_vine_wrap", 130, 130, 24), *VINE),
        x=0,
        y=0,
        z=340,
    )
    parts.append(vine)

    return s3d.assembly("sd_spooky_birdbath_pumpkin_chalice_feeder", *parts)
