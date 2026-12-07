"""Metric 6 m-class street light with separate, silhouette-following colliders."""
import sand3d as s3d
from urban_prop_kit import STEEL, DARK, WHITE, CONCRETE, prop_meta, at_box, at_cylinder, group, assembly

PIECE_META = prop_meta("urban_light_pole", "sidewalk.foundation", [600, 600], [600, 600, 6200], mountingSurface="sidewalk")
PIECE_META["no_collider"] = ["lamp_diffuser"]


def build():
    base = s3d.material(at_box("light_base", 600, 600, 150), *CONCRETE)
    pole = s3d.material(at_cylinder("light_pole", 180, 5650, z=150), *STEEL)
    arm = s3d.material(at_box("light_arm", 1400, 120, 120, x=600, z=5580), *STEEL)
    housing = s3d.material(at_box("lamp_housing", 500, 300, 180, x=1200, z=5520), *DARK)
    diffuser = s3d.material(at_box("lamp_diffuser", 440, 250, 20, x=1200, z=5500), *WHITE)
    return assembly("urban_light_pole", base, pole, arm, housing, diffuser)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/urban_light_pole.glb")
