import sand3d as s3d

WIDTH = 480
DEPTH = 480
HEIGHT = 840
CONCRETE = ("concrete", "#686B6E")
PUMPKIN = ("plastic", "#E66C1E")
MOSS = ("moss", "#446234")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wide_concrete_foot", 480, 70), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_foot_collar", 270, 45), *CONCRETE), z=70))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vine_wrapped_column", 125, 485), *CONCRETE), z=115))
        for i, (x, y) in enumerate(((-75, 0), (75, 0), (0, -75), (0, 75))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"column_vine_tuft_{i}", 45, 45), *MOSS), x=x, y=y, z=300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chalice_collar", 210, 45), *CONCRETE), z=600))
        parts.append(s3d.at(s3d.material(s3d.cone("pumpkin_chalice", 220, 195, d2=480), *PUMPKIN), z=645))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pumpkin_stem", 55, 80), *MOSS), z=840))
    return s3d.assembly("sd_spooky_birdbath_pumpkin_chalice_feeder", *parts)
