"""vanity_stool_velvet — 440x340x460 mm upholstered vanity stool, tapered brass-tipped birch legs."""
import sand3d as s3d

BIRCH = ("birch", "#DECDB4")
BRASS = ("brass", "#CFA13E")
VELVET = ("velvet", "#C48B96")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.loft(
                "tapered_leg",
                s3d.at(s3d.rect(36, 36), z=10),
                s3d.at(s3d.rect(26, 26), z=370),
            )
            leg = s3d.material(leg, *BIRCH)
            leg = s3d.at(leg, x=sx * 170, y=sy * 120)
            tip = s3d.at(s3d.material(s3d.box("brass_tip", 30, 30, 12), *BRASS),
                         x=sx * 170, y=sy * 120, z=0)
            parts += [leg, tip]
    cushion = s3d.box("velvet_cushion", 440, 340, 90)
    cushion = s3d.chamfer(cushion, 25)
    cushion = s3d.material(cushion, *VELVET)
    cushion = s3d.at(cushion, z=370)
    parts.append(cushion)
    return s3d.assembly("vanity_stool_velvet", *parts)
