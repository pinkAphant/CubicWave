"""Commercial 3-compartment stainless scullery sink (2200x760x1320 mm).

Six tubular legs with cross-braces, continuous top with three deeply cut basin
cavities and drain strainers, ribbed drainboards, backsplash, arched chrome
gooseneck pre-rinse sprayer.
"""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
CHROME = ("chrome", "#DCE2E8")


def build():
  with s3d.facets(10):
    parts = []
    n = 0
    for x in (-980, 0, 980):
        for y in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder("sink_leg_%d" % n, 50, 780), *STEEL), x=x, y=y, z=0))
            n += 1
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_a", 1990, 36, 36), *STEEL), y=-280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_b", 1990, 36, 36), *STEEL), y=280, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_c", 36, 560, 36), *STEEL), z=110))

    top = s3d.at(s3d.material(s3d.box("sink_top", 2200, 760, 60), *STEEL), z=780)
    for bx in (-640, 0, 640):
        top = s3d.cut(top, s3d.at(s3d.box("basin_cavity", 440, 520, 380), x=bx, z=460))
    parts.append(top)

    for i, bx in enumerate((-640, 0, 640)):
        parts.append(s3d.at(s3d.material(s3d.box("basin_floor_%d" % i, 460, 540, 10), *STEEL), x=bx, z=772))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drain_strainer_%d" % i, 90, 50), *CHROME), x=bx, z=740))

    parts.append(s3d.at(s3d.material(s3d.box("drainboard_l", 330, 700, 30), *STEEL), x=935, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("drainboard_r", 330, 700, 30), *STEEL), x=-935, z=840))
    for j, dx in enumerate((-935, 935)):
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.box("board_rib_%d_%d" % (j, i), 300, 30, 16), *STEEL), x=dx, y=-240 + i * 120, z=870))

    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 2200, 60, 200), *STEEL), y=350, z=840))

    parts.append(s3d.at(s3d.material(s3d.cylinder("sprayer_base", 90, 60), *CHROME), x=-320, z=840))
    parts.append(s3d.at(s3d.material(s3d.torus("sprayer_neck", 420, 36), *CHROME), ry=90, x=-320, z=1090))
    parts.append(s3d.at(s3d.material(s3d.cylinder("sprayer_spout", 36, 190), *CHROME), x=-320, y=-210, z=910))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spray_head", 80, 60), *CHROME), x=-320, y=-210, z=850))
    parts.append(s3d.at(s3d.material(s3d.tube("sprayer_spring", 60, 34, 120), *STEEL), x=-320, y=-210, z=970))

    return s3d.assembly("diner_triple_scullery_sink", *parts)
