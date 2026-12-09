"""80s chrome cantilevered tubular coffee table with smoked glass top."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#8898A4")


def build():
    parts = []
    # Twin tubular chrome sled runners at z=0..24
    for side, sx in [("left", -520), ("right", 520)]:
        runner = s3d.at(
            s3d.material(s3d.box(f"chrome_runner_{side}", 40, 620, 24), *CHROME),
            x=sx,
            z=0,
        )
        parts.append(runner)

    # Twin vertical chrome tubular posts at z=24..380
    for side, sx in [("left", -520), ("right", 520)]:
        post = s3d.at(
            s3d.material(s3d.box(f"chrome_post_{side}", 40, 40, 356), *CHROME),
            x=sx,
            y=220,
            z=24,
        )
        parts.append(post)

    # Top cantilevered chrome crossbar frame at z=380..420 (1120 x 620)
    crossbar = s3d.at(
        s3d.material(s3d.box("chrome_crossbar", 1120, 40, 40), *CHROME),
        y=220,
        z=380,
    )
    parts.append(crossbar)

    # Smoked glass bevelled top at z=380..420 (1040 x 540)
    glass_top = s3d.at(
        s3d.material(s3d.box("smoked_glass_top", 1040, 540, 40), *GLASS),
        z=380,
    )
    parts.append(glass_top)

    return s3d.assembly("coffee_table_chrome_glass", *parts)
