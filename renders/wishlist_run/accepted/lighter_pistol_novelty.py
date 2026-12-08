"""Novelty miniature revolver-shaped chrome table lighter on walnut display stand."""
import sand3d as s3d

CHROME = ("chrome", "#BCC4CC")
WALNUT = ("walnut", "#6A482E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Walnut display stand seated at z=0
    stand = s3d.at(s3d.material(s3d.box("walnut_display_stand", 118, 26, 14), *WALNUT), x=0, y=0, z=0)
    parts.append(stand)

    # Miniature revolver body seated on stand at z=14
    frame = s3d.at(s3d.material(s3d.box("revolver_frame", 68, 18, 26), *CHROME), x=-12, y=0, z=14)
    grip = s3d.at(s3d.material(s3d.box("revolver_grip", 22, 18, 48), *WALNUT), x=-38, y=0, z=14)
    barrel = s3d.at(s3d.material(s3d.box("revolver_barrel", 56, 14, 14), *CHROME), x=31, y=0, z=28)
    cylinder = s3d.at(s3d.material(s3d.box("revolver_cylinder", 24, 22, 22), *BRASS), x=-4, y=0, z=22)
    parts.extend([frame, grip, barrel, cylinder])

    # Muzzle jet nozzle + flint striker wheel
    with s3d.facets(8):
        nozzle = s3d.at(s3d.material(s3d.cylinder("muzzle_jet_nozzle", 10, 14), *BRASS), x=59, y=0, z=35, ry=90)
        striker = s3d.at(s3d.material(s3d.cylinder("flint_striker_wheel", 14, 10), *BRASS), x=-22, y=0, z=40)
    parts.extend([nozzle, striker])

    return s3d.assembly("lighter_pistol_novelty", *parts)
