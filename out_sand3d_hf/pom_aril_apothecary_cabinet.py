"""Walnut and crimson-lacquer apothecary cabinet with brass crown molding, carved shelf bays, and hinged glass-framed door."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3520")
CRIMSON = ("painted_metal", "#8C1D2F")
BRASS = ("brass", "#D4A448")
GLASS = ("glass", "#D9ECEF")
CERAMIC = ("ceramic", "#A62639")

WIDTH = 720
DEPTH = 400
HEIGHT = 1480
WALL = 24


def build():
    parts = []
    # Four walnut feet (60 x 60 x 110) at z=0..110
    for fx in (-300, 300):
        for fy in (-140, 140):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"foot_ferrule_{fx}_{fy}", 68, 68, 26), *BRASS),
                    x=fx,
                    y=fy,
                    z=0,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"cabinet_foot_{fx}_{fy}", 60, 60, 84), *WALNUT),
                    x=fx,
                    y=fy,
                    z=26,
                )
            )

    # Main walnut carcass (720 x 380 x 1280) at z=110..1390, y=10 (spans -180..200)
    carc_outer = s3d.at(
        s3d.material(s3d.box("cabinet_carcass", WIDTH, DEPTH - 20, 1280), *WALNUT),
        y=10,
        z=110,
    )
    # Three carved interior bays breaking the front face at y=-180
    cutters = []
    for bz in (150, 560, 970):
        cutters.append(
            s3d.at(
                s3d.box(f"bay_cut_{bz}", WIDTH - 2 * WALL, DEPTH - 40, 360),
                x=0,
                y=-20,
                z=bz,
            )
        )
    carcass = s3d.cut(carc_outer, *cutters)
    parts.append(carcass)

    # Stepped crimson crown plinth at z=1390..1450 (760 x 420 x 60)
    parts.append(
        s3d.at(
            s3d.material(s3d.box("crown_cornice", WIDTH + 40, DEPTH + 20, 60), *CRIMSON),
            y=0,
            z=1390,
        )
    )
    # Brass pomegranate finial on top at z=1450..1530
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("crown_collar", 80, 20), *BRASS),
                y=0,
                z=1450,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("crown_pomegranate", 70), *CERAMIC),
                y=0,
                z=1470,
            )
        )

    # Ceramic apothecary jars inside bays
    with s3d.facets(8):
        for jx in (-180, 0, 180):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"apothecary_jar_{jx}", 76, 130), *CERAMIC),
                    x=jx,
                    y=20,
                    z=560,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"jar_lid_{jx}", 58, 22), *BRASS),
                    x=jx,
                    y=20,
                    z=690,
                )
            )

    # Hinged left-swinging framed door at front (y=-190, spans -200..-180)
    door_frame_outer = s3d.at(
        s3d.material(s3d.box("door_frame", WIDTH - 20, 20, 1240), *CRIMSON),
        x=0,
        y=-190,
        z=130,
    )
    door_cut = s3d.at(s3d.box("door_window_cut", WIDTH - 140, 40, 1100), x=0, y=-190, z=200)
    door_frame = s3d.cut(door_frame_outer, door_cut)
    door_glass = s3d.at(
        s3d.material(s3d.box("door_glass_pane", WIDTH - 140, 8, 1100), *GLASS),
        x=0,
        y=-190,
        z=200,
    )
    door_pull = s3d.at(
        s3d.material(s3d.box("door_brass_pull", 20, 24, 140), *BRASS),
        x=290,
        y=-212,
        z=700,
    )
    door_grp = s3d.group("apothecary_door_grp", door_frame, door_glass, door_pull)
    parts.append(
        s3d.joint(
            "apothecary_door_hinge",
            door_grp,
            on=s3d.bbox(carcass, "-X-Y"),
            kind="revolute",
            axis="Z",
            range=(0, 105),
        )
    )

    return s3d.assembly("pom_aril_apothecary_cabinet", *parts)
