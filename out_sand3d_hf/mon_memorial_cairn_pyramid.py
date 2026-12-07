"""Trailhead stacked-rock memorial pyramid cairn (1800x1800x2200 mm): six nested
coarse-faceted rock courses, inset tilted brass marker plaque, copper survey-cap
dome."""
import sand3d as s3d

ROCK = ("rock", "#6B6E70")
CONCRETE = ("concrete", "#9A9A94")
BRASS = ("brass", "#C9963B")
COPPER = ("copper", "#B0653A")

COURSES = 6
CH = 337
TOP_Z = COURSES * CH  # 2022


def build():
    parts = []
    for i in range(COURSES):
        w = int(1800 - (1800 - 420) * i / (COURSES - 1))
        course = s3d.chamfer(s3d.box(f"rock_course_{i}", w, w, CH), 30)
        course = s3d.at(course, z=i * CH)
        parts.append(s3d.material(course, *ROCK))

    # mortar bed under the survey cap
    bed = s3d.at(s3d.box("mortar_bed", 460, 460, 20), z=TOP_Z)
    parts.append(s3d.material(bed, *CONCRETE))

    plaque = s3d.at(s3d.box("brass_marker_plaque", 320, 24, 220),
                    rx=-12, x=0, y=-630, z=840)
    parts.append(s3d.material(plaque, *BRASS))

    with s3d.facets(10):
        cap = s3d.dome("copper_survey_cap", 340, 158)
    cap = s3d.at(cap, z=TOP_Z + 20)
    parts.append(s3d.material(cap, *COPPER))

    return s3d.assembly("mon_memorial_cairn_pyramid", *parts)
