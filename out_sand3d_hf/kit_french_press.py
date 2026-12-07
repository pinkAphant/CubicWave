"""Countertop glass French press coffee maker with plunger_slide joint."""
import math
import sand3d as s3d

GLASS = ("glass", "#D5EBF0")
CHROME = ("chrome", "#D8DDE3")
PLASTIC = ("plastic", "#222528")


def build():
    with s3d.facets(8):
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("chrome_base_ring", 110, 18), *CHROME),
            x=-20,
            y=0,
            z=0,
        )
        carafe_outer = s3d.cylinder("glass_carafe_outer", 100, 175)
        carafe_cut = s3d.at(s3d.cylinder("glass_carafe_cut", 78, 165), x=0, y=0, z=12)
        carafe = s3d.at(
            s3d.material(s3d.cut(carafe_outer, carafe_cut), *GLASS),
            x=-20,
            y=0,
            z=18,
        )
        top_collar = s3d.at(
            s3d.material(s3d.tube("chrome_top_collar", 110, 86, 16), *CHROME),
            x=-20,
            y=0,
            z=168,
        )
        domed_lid = s3d.at(
            s3d.material(s3d.cone("domed_lid", 106, 22, d2=64), *CHROME),
            x=-20,
            y=0,
            z=184,
        )

    # 3 vertical cage ribs (>=10mm wide) around carafe
    ribs = []
    for i, deg in enumerate([120, 210, 300]):
        rad = math.radians(deg)
        rx_pos = -20 + 50 * math.cos(rad)
        ry_pos = 50 * math.sin(rad)
        rib = s3d.at(
            s3d.material(s3d.box(f"cage_rib_{i+1}", 10, 10, 154), *CHROME),
            x=rx_pos,
            y=ry_pos,
            z=16,
            rz=deg,
        )
        ribs.append(rib)

    # Black plastic handle on +X with offset thicknesses to avoid coplanar faces
    h_top = s3d.at(
        s3d.material(s3d.box("handle_top_arm", 42, 12, 14), *PLASTIC),
        x=45,
        y=0,
        z=154,
    )
    h_bot = s3d.at(
        s3d.material(s3d.box("handle_bot_arm", 42, 12, 14), *PLASTIC),
        x=45,
        y=0,
        z=44,
    )
    h_grip = s3d.at(
        s3d.material(s3d.box("handle_vertical_grip", 16, 18, 130), *PLASTIC),
        x=67,
        y=0,
        z=41,
    )

    with s3d.facets(8):
        plunger_disc = s3d.at(
            s3d.material(s3d.cylinder("plunger_filter_disc", 72, 10), *CHROME),
            x=-20,
            y=0,
            z=135,
        )
        plunger_rod = s3d.at(
            s3d.material(s3d.cylinder("plunger_rod", 10, 80), *CHROME),
            x=-20,
            y=0,
            z=145,
        )
        plunger_knob = s3d.at(
            s3d.material(s3d.cylinder("plunger_knob", 28, 16), *CHROME),
            x=-20,
            y=0,
            z=214,
        )

    plunger_grp = s3d.group("plunger_slide_group", plunger_disc, plunger_rod, plunger_knob)
    s3d.joint(
        "plunger_slide",
        plunger_grp,
        on=s3d.bbox(domed_lid, "+Z"),
        kind="prismatic",
        axis="Z",
        range=(-90, 0),
    )

    return s3d.assembly(
        "kit_french_press",
        base_ring,
        carafe,
        top_collar,
        domed_lid,
        *ribs,
        h_top,
        h_bot,
        h_grip,
        plunger_grp,
    )
