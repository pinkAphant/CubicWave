"""Portable wooden-and-wire cheveaux-de-frise roadblock horse seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#8A6C48")
STEEL = ("steel", "#747A80")


def build():
    parts = []
    # Three crossed X-frames along X (spaced 750 mm apart)
    for idx, fx in enumerate((-750, 0, 750)):
        beam_a = s3d.at(
            s3d.material(s3d.box(f"x_frame_a_{idx}", 64, 64, 1020), *PINE),
            x=fx,
            y=0,
            z=480,
            rx=45,
        )
        beam_b = s3d.at(
            s3d.material(s3d.box(f"x_frame_b_{idx}", 64, 64, 1020), *PINE),
            x=fx,
            y=0,
            z=480,
            rx=-45,
        )
        parts.extend([beam_a, beam_b])

    # Central spine beam along Y at z=480
    spine = s3d.at(
        s3d.material(s3d.box("central_spine_beam", 1800, 72, 72), *PINE),
        x=0,
        y=0,
        z=444,
    )
    parts.append(spine)

    # Coiled steel concertina wire loops wrapped around spine
    with s3d.facets(8):
        for wx in (-600, -200, 200, 600):
            coil = s3d.at(
                s3d.material(s3d.torus(f"concertina_coil_{wx}", 420, 20), *STEEL),
                x=wx,
                y=0,
                z=480,
                ry=90,
            )
            parts.append(coil)

    return s3d.assembly("scrap_fort_barbed_wire_horse", *parts)
