"""Toxic Swamp Staff with twin brass serpent fangs and acid green droplets."""
import sand3d as s3d

BARK = ("bark", "#48422C")
BRASS = ("brass", "#8C8848")
ACID = ("light", "#68FF30")

SHAFT_H = 1520


def build():
    parts = []
    with s3d.facets(8):
        # Crooked swamp-wood shaft seated at z=0
        shaft = s3d.at(
            s3d.material(s3d.cone("swamp_wood_shaft", 44, SHAFT_H, d2=32), *BARK),
            z=0,
        )
        parts.append(shaft)

        # Twin brass serpent fangs at the top
        fang_l = s3d.at(
            s3d.material(s3d.cone("serpent_fang_left", 26, 220, d2=8), *BRASS),
            x=-36,
            z=SHAFT_H - 20,
            ry=-14,
        )
        fang_r = s3d.at(
            s3d.material(s3d.cone("serpent_fang_right", 26, 220, d2=8), *BRASS),
            x=36,
            z=SHAFT_H - 20,
            ry=14,
        )
        parts.extend([fang_l, fang_r])

        # Glowing acid green droplets dripping from the fangs
        for idx, (dx, dz) in enumerate(((-42, 1560), (42, 1540), (0, 1480))):
            drop = s3d.at(
                s3d.material(s3d.sphere(f"acid_droplet_{idx}", 24), *ACID),
                x=dx,
                z=dz,
            )
            parts.append(drop)

    return s3d.assembly("wizard_staff_toxic_sludge", *parts)
