"""Crimson-lacquered and granite courtyard pagoda lantern with open four-pillar firebox, amber light core, and flared eaves."""
import sand3d as s3d

ROCK = ("rock", "#686D73")
CRIMSON = ("painted_metal", "#8F1A2D")
BRASS = ("brass", "#D4A348")
AMBER = ("light", "#FFBA42")


def build():
    parts = []
    # Stepped granite base at z=0..90
    parts.append(
        s3d.at(
            s3d.material(s3d.box("pagoda_plinth_base", 460, 460, 50), *ROCK),
            z=0,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("pagoda_plinth_step", 360, 360, 40), *ROCK),
            z=50,
        )
    )

    # Fluted stone pedestal column at z=90..540
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("pagoda_column", 160, 450), *ROCK),
                z=90,
            )
        )

    # Crimson middle platform at z=540..590
    parts.append(
        s3d.at(
            s3d.material(s3d.box("firebox_platform", 340, 340, 50), *CRIMSON),
            z=540,
        )
    )

    # Four open corner pillars for firebox at z=590..850
    for px in (-120, 120):
        for py in (-120, 120):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"firebox_pillar_{px}_{py}", 40, 40, 260), *CRIMSON),
                    x=px,
                    y=py,
                    z=590,
                )
            )

    # Glowing amber light core centered inside firebox at z=590..850
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("amber_lantern_core", 130, 260), *AMBER),
                z=590,
            )
        )

    # Flared two-tier crimson pagoda roof at z=850..1030
    parts.append(
        s3d.at(
            s3d.material(s3d.wedge("pagoda_eave_lower", 480, 480, 90, top=280), *CRIMSON),
            z=850,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.wedge("pagoda_eave_upper", 320, 320, 90, top=140), *CRIMSON),
            z=940,
        )
    )

    # Brass jewel finial at z=1030..1130
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("finial_collar", 110, 24), *BRASS),
                z=1030,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("finial_jewel", 76), *BRASS),
                z=1054,
            )
        )

    return s3d.assembly("pom_garnet_lantern_pagoda", *parts)
