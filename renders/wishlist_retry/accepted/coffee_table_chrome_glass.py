"""80s chrome cantilevered tubular coffee table with smoked glass top."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#8898A4")


def build():
    parts = []
    # Twin chrome loop runners at z=0 (y=+-260)
    for side, sy in (("left", -1), ("right", 1)):
        runner = s3d.at(
            s3d.material(s3d.box(f"runner_{side}", 1120, 36, 32), *CHROME),
            x=0,
            y=sy * 260,
            z=0,
        )
        # Front upright riser (x=+420)
        riser_f = s3d.at(
            s3d.material(s3d.box(f"riser_front_{side}", 36, 36, 388), *CHROME),
            x=420,
            y=sy * 260,
            z=32,
        )
        # Rear upright riser (x=-420)
        riser_r = s3d.at(
            s3d.material(s3d.box(f"riser_rear_{side}", 36, 36, 388), *CHROME),
            x=-420,
            y=sy * 260,
            z=32,
        )
        # Side crossbar connecting front and rear risers under glass
        crossbar = s3d.at(
            s3d.material(s3d.box(f"crossbar_{side}", 840, 36, 32), *CHROME),
            x=0,
            y=sy * 260,
            z=390,
        )
        parts.extend([runner, riser_f, riser_r, crossbar])

    # Rear crossbar connecting left and right runners at z=0
    rear_bar = s3d.at(
        s3d.material(s3d.box("rear_crossbar", 36, 520, 32), *CHROME),
        x=-420,
        y=0,
        z=0,
    )
    parts.append(rear_bar)

    # Smoked glass bevelled top at z=420..460 (1120 x 620)
    glass_top = s3d.at(
        s3d.material(s3d.box("smoked_glass_top", 1120, 620, 40), *GLASS),
        x=0,
        y=0,
        z=420,
    )
    parts.append(glass_top)

    return s3d.assembly("coffee_table_chrome_glass", *parts)
