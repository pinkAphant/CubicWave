"""Iconic bright canary-yellow classic bath rubber duck."""
import sand3d as s3d

YELLOW = ("glossy_plastic", "#F7CF2E")
ORANGE = ("glossy_plastic", "#F07824")
BLACK = ("glossy_plastic", "#1D2025")


def build():
    with s3d.facets(10):
        # Plump flat-bottomed oval body seated at z=0
        body_raw = s3d.at(
            s3d.material(s3d.sphere("duck_body", 84), *YELLOW),
            y=10,
            z=-8,
        )
        floor_cutter = s3d.at(s3d.box("floor_cut", 140, 160, 40), y=10, z=-40)
        body = s3d.cut(body_raw, floor_cutter)

        # Upturned wedge tail at +Y (reaches y=67)
        tail = s3d.at(
            s3d.material(s3d.wedge("duck_tail", 36, 30, 34, top=8), *YELLOW),
            y=52,
            z=28,
            rz=180,
        )

        # Raised sculpted wing bosses on ±X (spanning x=-55..+55 = 110 mm)
        left_wing = s3d.at(
            s3d.material(s3d.cylinder("left_wing", 42, 18), *YELLOW),
            x=-55,
            y=12,
            z=20,
            ry=90,
        )
        right_wing = s3d.at(
            s3d.material(s3d.cylinder("right_wing", 42, 18), *YELLOW),
            x=37,
            y=12,
            z=20,
            ry=90,
        )

        # Round head sphere fused onto chest
        head = s3d.at(
            s3d.material(s3d.sphere("duck_head", 64), *YELLOW),
            y=-16,
            z=58,
        )

        # Protruding flat orange duck bill at -Y (reaches y=-67 -> total Y = 134 mm)
        bill = s3d.at(
            s3d.material(s3d.cylinder("duck_bill", 36, 28), *ORANGE),
            y=-39,
            z=74,
            rx=90,
        )

    eye_l = s3d.at(
        s3d.material(s3d.box("eye_left", 10, 10, 10), *BLACK),
        x=-16,
        y=-42,
        z=92,
    )
    eye_r = s3d.at(
        s3d.material(s3d.box("eye_right", 10, 10, 10), *BLACK),
        x=16,
        y=-42,
        z=92,
    )

    return s3d.assembly(
        "decor_rubber_duck_classic",
        body,
        tail,
        left_wing,
        right_wing,
        head,
        bill,
        eye_l,
        eye_r,
    )
