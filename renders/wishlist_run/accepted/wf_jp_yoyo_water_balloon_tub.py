"""Japanese festival yo-yo tsuri water-balloon fishing tub with 16 mini balloons."""
import sand3d as s3d

METAL = ("painted_metal", "#2868A6")
WATER = ("water", "#5BB8D4")
RUBBER_PINK = ("rubber", "#E0287A")
RUBBER_YELLOW = ("rubber", "#F5C518")

WIDTH = 1100
DEPTH = 850
HEIGHT = 740


def build():
    parts = []
    with s3d.facets(12):
        # Circular painted metal pool tub seated at z=0
        tub_outer = s3d.at(
            s3d.material(s3d.cylinder("festival_tub_outer", 1060, 620), *METAL),
            z=0,
        )
        tub_cavity = s3d.at(
            s3d.cylinder("festival_tub_cavity", 980, 580),
            z=60,
        )
        tub = s3d.cut(tub_outer, tub_cavity)
        parts.append(tub)

        # Water surface inside tub
        water = s3d.at(
            s3d.material(s3d.cylinder("festival_tub_water", 970, 420), *WATER),
            z=60,
        )
        parts.append(water)

        # 16 striped mini rubber balloons floating above water surface
        for i in range(16):
            bx = -360 + (i % 8) * 102
            by = -140 + (i // 8) * 180
            bz = 480 + (i % 3) * 24
            mat = RUBBER_PINK if i % 2 == 0 else RUBBER_YELLOW
            with s3d.facets(6):
                balloon = s3d.at(
                    s3d.material(s3d.sphere(f"mini_balloon_{i}", 96), *mat),
                    x=bx,
                    y=by,
                    z=bz,
                )
                parts.append(balloon)

    return s3d.assembly("wf_jp_yoyo_water_balloon_tub", *parts)
