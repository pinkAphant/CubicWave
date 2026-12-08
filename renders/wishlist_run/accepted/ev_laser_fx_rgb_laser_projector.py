"""Heavy festival laser head with cooling fins, shutter, and green beam lens on tripod."""
import sand3d as s3d

DARK = ("painted_metal", "#1B1E22")
ALU = ("aluminium", "#C4CCD4")
GREEN = ("light", "#30FF70")

WIDTH = 540
DEPTH = 520
HEIGHT = 1450


def build():
    parts = []
    with s3d.facets(12):
        # Heavy tripod base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("tripod_base", 340, 44), *DARK), z=0)
        column = s3d.at(s3d.material(s3d.cylinder("tripod_column", 96, 920), *DARK), z=44)
        parts.extend([base, column])

        # Main laser head housing (540 x 320 x 320)
        head = s3d.at(s3d.material(s3d.box("laser_head_housing", WIDTH, 320, 320), *DARK), z=964)
        parts.append(head)

        # Aluminium cooling fins on top and sides
        for i in range(5):
            fin = s3d.at(
                s3d.material(s3d.box(f"cooling_fin_{i}", 24, 280, 64), *ALU),
                x=-180 + i * 90,
                z=1284,
            )
            parts.append(fin)

        # Aperture shutter + glowing green beam lens on front (-Y)
        shutter = s3d.at(
            s3d.material(s3d.box("aperture_shutter", 220, 24, 220), *ALU),
            y=-168,
            z=1014,
        )
        with s3d.facets(8):
            lens = s3d.at(
                s3d.material(s3d.cylinder("green_beam_lens", 140, 32), *GREEN),
                y=-176,
                z=1124,
                rx=90,
            )
        parts.extend([shutter, lens])

    return s3d.assembly("ev_laser_fx_rgb_laser_projector", *parts)
