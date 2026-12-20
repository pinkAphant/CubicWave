"""Novelty miniature revolver-shaped chrome table lighter on walnut stand."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
CHROME = ("chrome", "#BCC4CC")
BRASS = ("brass", "#D8A84E")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(8):
        # Walnut display stand seated at z=0
        stand = s3d.at(
            s3d.material(s3d.box("walnut_display_stand", 118, 26, 14), *WALNUT),
            x=0,
            y=0,
            z=0,
        )
        parts.append(stand)

        # Chrome revolver grip angled down into stand
        grip = s3d.at(
            s3d.material(s3d.box("revolver_grip", 22, 20, 48), *CHROME),
            x=-36,
            y=0,
            z=12,
            ry=-16,
        )
        parts.append(grip)

        # Chrome revolver frame + cylinder drum
        frame = s3d.at(
            s3d.material(s3d.box("revolver_frame", 68, 22, 26), *CHROME),
            x=-4,
            y=0,
            z=48,
        )
        drum = s3d.at(
            s3d.material(s3d.cylinder("revolver_drum", 26, 28), *CHROME),
            x=-12,
            y=0,
            z=58,
            ry=90,
        )
        parts.extend([frame, drum])

        # Chrome barrel + brass muzzle jet nozzle + flame tip
        barrel = s3d.at(
            s3d.material(s3d.box("revolver_barrel", 52, 16, 16), *CHROME),
            x=48,
            y=0,
            z=54,
        )
        nozzle = s3d.at(
            s3d.material(s3d.cylinder("muzzle_jet_nozzle", 12, 14), *BRASS),
            x=74,
            y=0,
            z=62,
            ry=90,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("muzzle_flame_tip", 8, 12, d2=2), *FLAME),
            x=88,
            y=0,
            z=62,
            ry=90,
        )
        parts.extend([barrel, nozzle, flame])

    return s3d.assembly("lighter_pistol_novelty", *parts)
