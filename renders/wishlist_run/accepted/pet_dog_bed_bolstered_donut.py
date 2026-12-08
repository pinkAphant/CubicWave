"""Plush bolstered donut-rim dog bed with removable center cushion."""
import sand3d as s3d

VELVET = ("velvet", "#4A6FA5")
SHERPA = ("fabric", "#E8E2D4")


def build():
    parts = []
    with s3d.facets(12):
        # Outer velvet bolster ring (860 x 720 x 240)
        outer = s3d.at(s3d.extrude("velvet_bolster", s3d.ellipse(860, 720), 240), z=0)
        inner_cut = s3d.at(s3d.extrude("bolster_cavity", s3d.ellipse(620, 480), 220), z=20)
        bolster = s3d.material(s3d.cut(outer, inner_cut), *VELVET)
        parts.append(bolster)

        # Removable center sherpa cushion (620 x 480 x 140)
        cushion = s3d.at(s3d.extrude("sherpa_cushion", s3d.ellipse(620, 480), 140), z=20)
        parts.append(s3d.material(cushion, *SHERPA))

    return s3d.assembly("pet_dog_bed_bolstered_donut", *parts)
