"""ind_overhead_gantry_3m — 3000x1260x3100 mm indoor A-frame overhead gantry crane."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E6B01E")
DSTEEL = ("painted_metal", "#3A4048")
RUBBER = ("rubber", "#1C1E21")
STEEL = ("brushed_steel", "#B8BFC6")


def build():
    parts = []
    # caster wheels + raised base beams per end tower
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            for sy in (-1, 1):
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"gantry_caster_{tag}_{sy}", 140, 100), x=sx * 1380, y=sy * 520, z=0), *RUBBER))
            parts.append(s3d.material(
                s3d.at(s3d.box(f"caster_base_{tag}", 240, 1260, 140), x=sx * 1380, z=96), *YELLOW))

    # A-frame legs from the bases up to the girder
    for sx, tag in ((-1, "l"), (1, "r")):
        with s3d.facets(8):
            leg_a = s3d.wire(f"a_leg_a_{tag}", [(sx * 1380, -560, 200), (sx * 250, -60, 2800)], 80)
            leg_b = s3d.wire(f"a_leg_b_{tag}", [(sx * 1380, 560, 200), (sx * 250, 60, 2800)], 80)
        parts.append(s3d.material(leg_a, *YELLOW))
        parts.append(s3d.material(leg_b, *YELLOW))
        tie = s3d.at(s3d.cylinder(f"lower_tie_{tag}", 60, 940), x=sx * 1240, y=470, z=520, rx=90)
        parts.append(s3d.material(tie, *YELLOW))
        # gusset plates where the legs meet the girder
        parts.append(s3d.material(
            s3d.at(s3d.box(f"top_gusset_{tag}", 200, 260, 24), x=sx * 250, z=2802), *YELLOW))

    # overhead I-beam girder 2800..3100
    web = s3d.at(s3d.box("girder_web", 2700, 30, 240), z=2830)
    parts.append(s3d.material(web, *YELLOW))
    parts.append(s3d.material(
        s3d.at(s3d.box("girder_flange_bottom", 2700, 140, 30), z=2800), *YELLOW))
    parts.append(s3d.material(
        s3d.at(s3d.box("girder_flange_top", 2700, 140, 30), z=3070), *YELLOW))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"girder_endplate_{tag}", 20, 200, 300), x=sx * 1360, z=2800), *YELLOW))

    # rolling chain-hoist trolley with drum, chain, and hook
    trolley_body = s3d.at(s3d.box("hoist_trolley_body", 260, 200, 170), z=2600)
    tparts = [s3d.material(trolley_body, *DSTEEL)]
    with s3d.facets(8):
        for wx in (-90, 90):
            for wy in (-1, 1):
                tparts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"trolley_wheel_{wx}_{wy}", 70, 60), x=wx, y=wy * 96, z=2740, rx=90), *STEEL))
    with s3d.facets(8):
        drum = s3d.at(s3d.cylinder("hoist_drum", 160, 220), z=2380)
    tparts.append(s3d.material(drum, *DSTEEL))
    chain = s3d.at(s3d.cylinder("hoist_chain", 24, 200), z=2180)
    tparts.append(s3d.material(chain, *STEEL))
    with s3d.facets(8):
        hook = s3d.wire("lifting_hook", [(0, 0, 2180), (0, 0, 2070), (60, 0, 2020), (115, 0, 2070), (115, 0, 2130)], 34)
    tparts.append(s3d.material(hook, *DSTEEL))
    trolley = s3d.group("hoist_trolley", *tparts)
    s3d.joint("hoist_trolley_slide", trolley, on=s3d.bbox(web, "-Y-Z"),
              kind="prismatic", axis="X", range=(-1100, 1100))
    parts.append(trolley)

    return s3d.assembly("ind_overhead_gantry_3m", *parts)
