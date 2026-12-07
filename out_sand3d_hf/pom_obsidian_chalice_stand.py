"""Ritual obsidian and brass pedestal stand supporting a faceted hollow ruby-ceramic pomegranate chalice."""
import sand3d as s3d

OBSIDIAN = ("rock", "#24262B")
BRASS = ("brass", "#D6A84C")
RUBY = ("ceramic", "#9E1B30")
LIGHT = ("light", "#FF6B4A")


def build():
    parts = []
    # Stepped obsidian altar base at z=0..120
    parts.append(
        s3d.at(
            s3d.material(s3d.box("obsidian_base_low", 380, 380, 60), *OBSIDIAN),
            z=0,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("obsidian_base_high", 300, 300, 60), *OBSIDIAN),
            z=60,
        )
    )

    with s3d.facets(8):
        # Fluted obsidian pedestal column with brass collars at z=120..820
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("pedestal_lower_collar", 200, 30), *BRASS),
                z=120,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("pedestal_shaft", 140, 620), *OBSIDIAN),
                z=150,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("pedestal_upper_collar", 220, 30), *BRASS),
                z=770,
            )
        )

    # Altar top cradle slab at z=800..850
    parts.append(
        s3d.at(
            s3d.material(s3d.box("altar_cradle_slab", 280, 280, 50), *OBSIDIAN),
            z=800,
        )
    )

    with s3d.facets(8):
        # Brass chalice foot and stem at z=850..970
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("chalice_foot", 130, 24), *BRASS),
                z=850,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("chalice_stem", 40, 96), *BRASS),
                z=874,
            )
        )

        # Hollow ruby ceramic chalice cup at z=970..1130
        cup_outer = s3d.at(
            s3d.material(s3d.cone("chalice_cup", 80, 160, d2=180), *RUBY),
            z=970,
        )
        cup_cut = s3d.at(
            s3d.cone("chalice_cup_cavity", 50, 140, d2=144),
            z=1004,
        )
        parts.append(s3d.cut(cup_outer, cup_cut))

        # Glowing ruby nectar core inside chalice at z=1010..1030
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("chalice_nectar_glow", 84, 20), *LIGHT),
                z=1010,
            )
        )

    return s3d.assembly("pom_obsidian_chalice_stand", *parts)
