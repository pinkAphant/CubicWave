"""16-speed floor-standing drill press with tilting table and quill feed."""
import sand3d as s3d

STEEL = ("steel", "#464A50")
PAINT = ("painted_metal", "#586068")
CHROME = ("chrome", "#C4CCD2")

WIDTH = 480
DEPTH = 680
HEIGHT = 1620


def build():
    parts = []
    # Heavy cast base seated at z=0
    base = s3d.at(s3d.material(s3d.box("drill_base", 420, 520, 64), *STEEL), z=0)
    parts.append(base)

    # Vertical column
    with s3d.facets(12):
        column = s3d.at(s3d.material(s3d.cylinder("drill_column", 76, 1556), *STEEL), x=0, y=180, z=64)
        parts.append(column)

    # Tilting round worktable
    with s3d.facets(12):
        table = s3d.at(s3d.material(s3d.cylinder("work_table", 280, 28), *STEEL), x=0, y=-40, z=760)
        parts.append(table)

    # Top belt housing & motor head
    head = s3d.at(s3d.material(s3d.box("drill_head", 240, 420, 220), *PAINT), x=0, y=20, z=1400)
    motor = s3d.at(s3d.material(s3d.cylinder("motor_canopy", 220, 120), *PAINT), x=0, y=120, z=1500)
    parts.extend([head, motor])

    # Quill spindle + 3-spoke feed hub on prismatic joint
    with s3d.facets(12):
        quill = s3d.at(s3d.material(s3d.cylinder("quill_spindle", 36, 180), *CHROME), x=0, y=-120, z=1220)
        hub = s3d.at(s3d.material(s3d.cylinder("feed_hub", 64, 48), *CHROME), x=120, y=-120, z=1310, ry=90)
        spoke_grp = s3d.group("feed_spokes", hub)
        for i in range(3):
            sp = s3d.at(s3d.material(s3d.cylinder(f"feed_spoke_{i}", 16, 110), *CHROME), x=150, y=-120, z=1334, rx=i * 120)
            spoke_grp = s3d.group(f"feed_spokes_{i}", spoke_grp, sp)

    quill_joint = s3d.joint(
        "quill_feed",
        spoke_grp,
        on=s3d.bbox(head, "-X-Z"),
        kind="prismatic",
        axis="Z",
        range=(-120, 0),
    )
    parts.append(quill_joint)

    return s3d.assembly("bench_floor_drill_press", *parts)
