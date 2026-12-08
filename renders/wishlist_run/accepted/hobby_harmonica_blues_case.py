"""Open velvet-lined harmonica case with 10-hole diatonic blues harp."""
import sand3d as s3d

LEATHER = ("leather", "#23262C")
VELVET = ("velvet", "#234B8E")
CHROME = ("chrome", "#E0E6EC")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    # Open leather case (125 x 52 x 22)
    case_outer = s3d.at(s3d.material(s3d.box("blues_case_outer", 125, 52, 22), *LEATHER), z=0)
    case_cav = s3d.at(s3d.box("blues_case_cav", 113, 40, 16), z=8)
    parts.append(s3d.cut(case_outer, case_cav))

    # Velvet insert
    velvet = s3d.at(s3d.material(s3d.box("velvet_insert", 110, 36, 10), *VELVET), z=8)
    parts.append(velvet)

    # 10-hole diatonic blues harp seated on velvet
    harp_comb = s3d.at(s3d.material(s3d.box("brass_comb", 62, 16, 12), *BRASS), x=-12, z=18)
    harp_cover = s3d.at(s3d.material(s3d.box("chrome_cover", 64, 18, 10), *CHROME), x=-12, z=22)
    parts.extend([harp_comb, harp_cover])

    return s3d.assembly("hobby_harmonica_blues_case", *parts)
