"""Percussion display table with maracas, claves, and guiro."""
import sand3d as s3d

WIDTH = 880
DEPTH = 480
HEIGHT = 780
TOP = 720
PINE = ("pine", "#c49b63")
RED = ("painted_metal", "#d63447")
BLUE = ("painted_metal", "#2f6690")
WALNUT = ("walnut", "#6b4226")
OAK = ("oak", "#b87d43")


def build():
    parts = [s3d.at(s3d.material(s3d.box("pine_tabletop", WIDTH, DEPTH, 60), *PINE), z=TOP)]
    for x in (-370, 370):
        for y in (-170, 170):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{x}_{y}", 60, 60, TOP), *PINE), x=x, y=y, z=0))
    with s3d.facets(8):
        for i, (x, y, mat) in enumerate(((-250, 0, RED), (-150, 0, BLUE))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"maraca_gourd_{i}", 120), *mat), x=x, y=y, z=TOP + 60))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"maraca_handle_{i}", 28, 140), *WALNUT), x=x, y=y, z=TOP + 180))
        for i, x in enumerate((40, 100)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hardwood_clave_{i}", 30, 180), *WALNUT), x=x, y=-80, z=TOP + 60, ry=90))
    guiro = s3d.at(s3d.material(s3d.box("ribbed_guiro", 220, 70, 70), *OAK), x=180, y=80, z=TOP + 60)
    parts.append(guiro)
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"guiro_rib_{i}", 12, 80, 12), *WALNUT), x=110 + i * 35, y=80, z=TOP + 130))
    return s3d.assembly("wf_carnival_maraca_clave_table", *parts)
