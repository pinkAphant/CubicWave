"""Retro 1970s ducktail decklid spoiler with rubber gasket."""
import sand3d as s3d

PAINT = ("painted_metal", "#C83428")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Swept-up ducktail curved lip wing (1420 x 240 x 160)
    with s3d.facets(10):
        for i in range(10):
            t = i / 9.0
            x_pos = -639 + int(t * 1278)
            z_pos = int(120 - 100 * (t - 0.5) ** 2)
            parts.append(s3d.at(s3d.material(s3d.box(f"ducktail_lip_{i}", 142, 240, 16), *PAINT), x=x_pos, z=z_pos))

        # Rubber base gasket seated at z=0
        parts.append(s3d.at(s3d.material(s3d.box("ducktail_gasket", 1380, 220, 12), *RUBBER), z=0))

    return s3d.assembly("mod_ducktail_rear_spoiler", *parts)
