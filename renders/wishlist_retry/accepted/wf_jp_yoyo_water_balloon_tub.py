"""Festival yo-yo tsuri water-balloon fishing tub with 16 striped mini balloons."""
import math
import sand3d as s3d

METAL = ("painted_metal", "#2868A6")
WATER = ("water", "#5BB8D4")
PINK = ("rubber", "#E0287A")
YELLOW = ("rubber", "#F5C518")


def build():
    parts = []
    with s3d.facets(12):
        tub_outer = s3d.cylinder("festival_tub_outer", 850, 520)
        tub_cut = s3d.at(s3d.cylinder("festival_tub_cavity", 790, 500), z=24)
        tub = s3d.at(s3d.material(s3d.cut(tub_outer, tub_cut), *METAL), z=0)
        parts.append(tub)

        water = s3d.at(s3d.material(s3d.cylinder("festival_tub_water", 784, 420), *WATER), z=24)
        parts.append(water)

        for i in range(16):
            angle = i * (2 * math.pi / 16)
            r = 290 if i % 2 == 0 else 210
            bx = int(round(r * math.cos(angle)))
            by = int(round(r * math.sin(angle)))
            mat = PINK if i % 2 == 0 else YELLOW
            with s3d.facets(4):
                balloon = s3d.at(s3d.material(s3d.sphere(f"mini_balloon_{i}", 110), *mat), x=bx, y=by, z=420)
                parts.append(balloon)

    return s3d.assembly("wf_jp_yoyo_water_balloon_tub", *parts)
