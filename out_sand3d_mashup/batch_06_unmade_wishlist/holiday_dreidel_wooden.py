"""Four-sided painted wooden Hanukkah dreidel on display base (70x70x110 mm)."""
import sand3d as s3d

OAK = ("oak", "#B57D46")
BLUE = ("painted_metal", "#235BB5")
GOLD = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("dreidel_stand", 64, 64, 12), *OAK), 2),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("dreidel_cube", 46, 46, 46), *BLUE), 3), z=34),
        s3d.at(s3d.material(s3d.box("letter_panel", 30, 48, 30), *GOLD), z=42),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("dreidel_tip", 36, 22, 4), *OAK), z=34, rx=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dreidel_stem", 14, 30), *OAK), z=80))
    return s3d.assembly("holiday_dreidel_wooden", *parts)
