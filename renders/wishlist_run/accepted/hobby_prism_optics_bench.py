"""Optical bench track holding a triangular glass dispersion prism and laser pointer."""
import sand3d as s3d

ALU = ("aluminium", "#32363E")
GLASS = ("glass", "#E6F7FA")
BRASS = ("brass", "#D8A84E")
DARK = ("painted_metal", "#23262C")
RED = ("light", "#FF3B30")


def build():
    parts = []
    # Optical bench rail seated at z=0
    rail = s3d.at(s3d.material(s3d.box("optics_rail", 260, 110, 16), *ALU), z=0)
    parts.append(rail)

    # Brass post supporting the 60-degree glass prism
    with s3d.facets(8):
        post = s3d.at(s3d.material(s3d.cylinder("prism_post", 24, 34), *BRASS), x=0, y=0, z=16)
        parts.append(post)

    # Equilateral glass prism (60 mm side, 50 mm tall)
    prism = s3d.at(
        s3d.material(s3d.extrude("dispersion_prism", s3d.polygon(3, 60), 50), *GLASS),
        x=0,
        y=0,
        z=50,
    )
    parts.append(prism)

    # Laser pointer housing on the left end of the rail
    laser = s3d.at(
        s3d.material(s3d.box("laser_housing", 64, 28, 28), *DARK),
        x=-90,
        y=0,
        z=16,
    )
    with s3d.facets(8):
        beam = s3d.at(
            s3d.material(s3d.cylinder("laser_beam", 8, 36), *RED),
            x=-58,
            y=0,
            z=30,
            ry=90,
        )
        parts.extend([laser, beam])

    return s3d.assembly("hobby_prism_optics_bench", *parts)
