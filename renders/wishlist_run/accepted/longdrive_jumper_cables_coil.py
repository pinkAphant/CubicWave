"""Coiled heavy-duty jumper cables with four copper jaw alligator clamps."""
import sand3d as s3d

RUBBER_RED = ("rubber", "#C82824")
RUBBER_BLACK = ("rubber", "#222428")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    with s3d.facets(10):
        # Twin coiled cable loops seated at z=0 (torus spans z=-24..+24)
        for name, mat, x_off, y_off in [
            ("jumper_cable_red", RUBBER_RED, -45, 0),
            ("jumper_cable_black", RUBBER_BLACK, 45, 0),
        ]:
            coil = s3d.at(
                s3d.material(s3d.torus(name, 220, 24), *mat),
                x=x_off,
                y=y_off,
                z=46,
            )
            parts.append(coil)

        # Four copper jaw alligator clamps at cable ends
        for idx, (cx, cy, mat) in enumerate([
            (-130, -60, RUBBER_RED),
            (-130, 60, RUBBER_BLACK),
            (130, -60, RUBBER_RED),
            (130, 60, RUBBER_BLACK),
        ]):
            clamp = s3d.at(
                s3d.material(s3d.box(f"alligator_clamp_{idx}", 48, 24, 24), *COPPER),
                x=cx,
                y=cy,
                z=34,
            )
            parts.append(clamp)

    return s3d.assembly("longdrive_jumper_cables_coil", *parts)
