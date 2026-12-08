"""Coiled brass French horn holiday wall swag with velvet bow and pine sprig."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
VELVET = ("velvet", "#B82525")
PINE = ("plastic", "#215732")


def build():
    parts = []
    with s3d.facets(8):
        # Flared brass bell seated at z=0
        bell = s3d.at(
            s3d.material(s3d.cone("horn_flared_bell", 140, 110, d2=42), *BRASS),
            x=-60,
            y=-20,
            z=0,
            ry=180,
        )
        # Coiled brass tubing loops
        coil_outer = s3d.at(
            s3d.material(s3d.torus("horn_coil_outer", 180, 24), *BRASS),
            x=20,
            y=0,
            z=190,
            rx=90,
        )
        coil_inner = s3d.at(
            s3d.material(s3d.torus("horn_coil_inner", 110, 20), *BRASS),
            x=20,
            y=0,
            z=190,
            rx=90,
        )
        # Connecting leadpipe tube
        leadpipe = s3d.at(
            s3d.material(s3d.cylinder("horn_leadpipe", 20, 160), *BRASS),
            x=-60,
            y=-20,
            z=100,
            ry=25,
        )
        # Three brass valve buttons
        for i in range(3):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"horn_valve_{i}", 18, 48), *BRASS),
                    x=10 + i * 26,
                    y=-10,
                    z=270,
                )
            )
        # Velvet ribbon bow at top
        bow_l = s3d.at(
            s3d.material(s3d.box("velvet_bow_left", 56, 24, 44), *VELVET),
            x=-28,
            y=-12,
            z=310,
            ry=-20,
        )
        bow_r = s3d.at(
            s3d.material(s3d.box("velvet_bow_right", 56, 24, 44), *VELVET),
            x=28,
            y=-12,
            z=310,
            ry=20,
        )
        bow_knot = s3d.at(
            s3d.material(s3d.box("velvet_bow_knot", 28, 28, 28), *VELVET),
            x=0,
            y=-14,
            z=316,
        )
        # Pine sprig
        sprig = s3d.at(
            s3d.material(s3d.box("pine_sprig", 18, 18, 70), *PINE),
            x=0,
            y=10,
            z=310,
            ry=35,
        )

    parts.extend([bell, coil_outer, coil_inner, leadpipe, bow_l, bow_r, bow_knot, sprig])
    return s3d.assembly("xmas_brass_horn_wall_decor", *parts)
