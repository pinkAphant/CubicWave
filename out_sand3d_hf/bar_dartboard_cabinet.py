"""Wall-mounted pub walnut dartboard cabinet with twin hinged doors."""
import sand3d as s3d

WALNUT = ("walnut", "#593722")
FOAM_BLK = ("foam", "#22252A")
FOAM_CRM = ("foam", "#F0EAD8")
FOAM_RED = ("foam", "#C82824")
FOAM_GRN = ("foam", "#2E7A48")
CHALK = ("plastic", "#1E2226")

WIDTH = 600
DEPTH = 140
HEIGHT = 640


def build():
    parts = []
    # Shallow hollowed walnut cabinet box (600 x 110 x 640) at y=+15 (y=-40..+70)
    cab_outer = s3d.at(
        s3d.material(s3d.box("dart_cabinet_box", WIDTH, 110, HEIGHT), *WALNUT),
        y=15,
        z=0,
    )
    cab_cav = s3d.at(
        s3d.box("dart_cabinet_cavity", WIDTH - 48, 86, HEIGHT - 48),
        y=-5,
        z=24,
    )
    cab_box = s3d.cut(cab_outer, cab_cav)
    parts.append(cab_box)

    # Circular faceted bristle dartboard (d=450, facets(20)) seated against back wall at y=+38
    with s3d.facets(20):
        board_outer = s3d.at(
            s3d.material(s3d.cylinder("dartboard_outer_black", 450, 26), *FOAM_BLK),
            y=40,
            z=320,
            rx=90,
        )
        ring_cream = s3d.at(
            s3d.material(s3d.cylinder("dartboard_ring_cream", 340, 10), *FOAM_CRM),
            y=14,
            z=320,
            rx=90,
        )
        parts.extend([board_outer, ring_cream])

    with s3d.facets(12):
        ring_green = s3d.at(
            s3d.material(s3d.cylinder("dartboard_outer_bull", 96, 10), *FOAM_GRN),
            y=4,
            z=320,
            rx=90,
        )
        bull_red = s3d.at(
            s3d.material(s3d.cylinder("dartboard_bullseye", 44, 10), *FOAM_RED),
            y=-6,
            z=320,
            rx=90,
        )
        parts.extend([ring_green, bull_red])

    # Twin panelled walnut cabinet doors with matte-black chalkboard score panels on inner faces
    for side, cx, jname, janchor, jaxis in [
        ("left", -150, "dart_door_l", "-X-Y", "-Z"),
        ("right", 150, "dart_door_r", "+X-Y", "Z"),
    ]:
        door_panel = s3d.at(
            s3d.material(s3d.box(f"dart_door_panel_{side}", 296, 22, HEIGHT), *WALNUT),
            x=cx,
            y=-58,
            z=0,
        )
        chalk = s3d.at(
            s3d.material(s3d.box(f"dart_chalkboard_{side}", 220, 10, 520), *CHALK),
            x=cx,
            y=-42,
            z=60,
        )
        door_grp = s3d.group(f"dart_door_group_{side}", door_panel, chalk)
        joint = s3d.joint(
            jname,
            door_grp,
            on=s3d.bbox(cab_box, janchor),
            kind="revolute",
            axis=jaxis,
            range=(0, 165),
        )
        parts.append(joint)

    return s3d.assembly("bar_dartboard_cabinet", *parts)
