"""Carved wooden nose-shaped eyeglass holder stand on oval plinth (100x90x155 mm)."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
WALNUT = ("walnut", "#5A3820")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("nose_plinth", 96, 86, 18), *WALNUT), 4),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("nose_bridge", 44, 48, 128), *OAK), 10), y=8, z=18),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("nose_tip", 48, 38, 44), *OAK), 12), y=-22, z=32),
        s3d.at(s3d.material(s3d.box("mustache_ledge", 72, 20, 14), *WALNUT), y=-12, z=18),
    ]
    return s3d.assembly("nightstand_glasses_stand_nose", *parts)
