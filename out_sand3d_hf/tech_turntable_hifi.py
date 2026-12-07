"""Classic walnut belt-drive turntable with framed glass dust cover."""
import sand3d as s3d

W, D, H = 440, 360, 148
WALNUT = ("walnut", "#6C4628")
BLACK = ("glossy_plastic", "#1D1F24")
ALUMINIUM = ("aluminium", "#D4D9DF")
CHROME = ("chrome", "#D8DDE3")
RED = ("plastic", "#B52E32")
GLASS = ("glass", "#DCEFF2")
RUBBER = ("rubber", "#202225")


def build():
    s3d.facets(4).__enter__()
    p = []
    for x in (-176, 176):
        for y in (-136, 136):
            p.append(s3d.at(s3d.material(s3d.cylinder(f"isolation_foot_{x}_{y}", 42, 12), *RUBBER), x=x, y=y, z=0))
    plinth = s3d.at(s3d.material(s3d.box("chunky_walnut_plinth", W, D, 36), *WALNUT), z=12)
    p.append(plinth)
    p.append(s3d.at(s3d.material(s3d.box("black_top_deck", 424, 344, 10), *BLACK), z=48))
    with s3d.facets(8):
        p.append(s3d.at(s3d.material(s3d.polygon if False else s3d.cylinder("sixteen_gon_platter", 286, 16), *ALUMINIUM), x=-52, y=0, z=58))
        p.append(s3d.at(s3d.material(s3d.cylinder("vinyl_lp_disc", 276, 10), *BLACK), x=-52, y=0, z=74))
        p.append(s3d.at(s3d.material(s3d.cylinder("red_record_label", 76, 10), *RED), x=-52, y=0, z=84))
        p.append(s3d.at(s3d.material(s3d.cylinder("chrome_spindle", 10, 20), *CHROME), x=-52, y=0, z=94))
        p.append(s3d.at(s3d.material(s3d.cylinder("speed_knob", 30, 18), *CHROME), x=-192, y=-152, z=58))
    # Chrome S-arm sweeps from its rear-right pivot to the record.
    p.append(s3d.at(s3d.material(s3d.cylinder("tonearm_pivot", 42, 32), *CHROME), x=164, y=102, z=58))
    arm = s3d.wire("s_shaped_tonearm", [(164, 102, 94), (178, 60, 96), (174, 4, 94), (142, -54, 90), (96, -82, 88)], 10)
    p.append(s3d.material(arm, *CHROME))
    p.append(s3d.at(s3d.material(s3d.cylinder("tonearm_counterweight", 30, 34), *CHROME), x=164, y=122, z=86, rx=90))
    p.append(s3d.at(s3d.material(s3d.box("black_headshell", 28, 46, 12), *BLACK), x=92, y=-88, z=82, rz=-28))
    # Closed dust cover: five independent thick glass walls, no solid filled box.
    cover_parts = [
        s3d.at(s3d.material(s3d.box("dust_cover_glass_top", 432, 352, 10), *GLASS), z=138),
        s3d.at(s3d.material(s3d.box("dust_cover_glass_front", 432, 10, 80), *GLASS), y=-171, z=58),
        s3d.at(s3d.material(s3d.box("dust_cover_glass_rear", 432, 10, 80), *GLASS), y=171, z=58),
        s3d.at(s3d.material(s3d.box("dust_cover_glass_left", 10, 332, 80), *GLASS), x=-211, z=58),
        s3d.at(s3d.material(s3d.box("dust_cover_glass_right", 10, 332, 80), *GLASS), x=211, z=58),
    ]
    cover = s3d.group("dust_cover_leaf", *cover_parts)
    s3d.joint("dust_cover_hinge", cover, on=s3d.bbox(plinth, "+Y+Z"), kind="revolute", axis="X", range=(0, 72))
    p.append(cover)
    return s3d.assembly("tech_turntable_hifi", *p)
