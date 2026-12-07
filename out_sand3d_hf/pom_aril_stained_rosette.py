"""Carved stone rosette window screen with wrought-iron radial tracery and ruby-amber stained glass."""
import sand3d as s3d

ROCK = ("rock", "#6D7178")
STEEL = ("steel", "#34383E")
RUBY_GLASS = ("glass", "#C82840")
AMBER_LIGHT = ("light", "#FFB84D")

WIDTH = 960
DEPTH = 140
HEIGHT = 1120


def build():
    parts = []
    # Stone threshold plinth at z=0..80
    parts.append(
        s3d.at(
            s3d.material(s3d.box("rosette_plinth", WIDTH, DEPTH + 40, 80), *ROCK),
            z=0,
        )
    )

    # Carved outer stone surround frame with open circular aperture at z=80..1080
    frame_outer = s3d.at(
        s3d.material(s3d.box("stone_surround", WIDTH - 40, DEPTH, 1000), *ROCK),
        z=80,
    )
    with s3d.facets(8):
        aperture_cut = s3d.at(
            s3d.cylinder("rosette_aperture_cut", 740, DEPTH + 40),
            x=0,
            y=0,
            z=210,
            rx=90,
        )
    frame = s3d.cut(frame_outer, aperture_cut)
    parts.append(frame)

    # Translucent ruby stained-glass disc inside aperture
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("ruby_stained_glass", 740, 12), *RUBY_GLASS),
                x=0,
                y=0,
                z=210,
                rx=90,
            )
        )

        # Wrought-iron radial mullions centered at z=580 (4 diametric bars with distinct Y thicknesses)
        parts.append(
            s3d.at(
                s3d.material(s3d.box("iron_mullion_0", 22, 152, 740), *STEEL),
                x=0,
                y=0,
                z=210,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.box("iron_mullion_90", 740, 162, 22), *STEEL),
                x=0,
                y=0,
                z=569,
            )
        )
        for idx, ang in enumerate((45, 135)):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"iron_mullion_{ang}", 22, 172 + idx * 10, 740), *STEEL),
                    x=0,
                    y=0,
                    z=310,
                    ry=ang,
                )
            )

        # Central amber oculus medallion protruding proud of stone_surround (d=140)
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("iron_oculus_ring", 200, 196), *STEEL),
                x=0,
                y=98,
                z=480,
                rx=90,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("amber_oculus_core", 160), *AMBER_LIGHT),
                x=0,
                y=0,
                z=500,
            )
        )

    return s3d.assembly("pom_aril_stained_rosette", *parts)
