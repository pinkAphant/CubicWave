"""Heavy-duty wheeled battery starter-charger with copper booster clamps."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
COPPER = ("copper", "#B86E3C")
BLACK = ("rubber", "#222428")
DIAL = ("ceramic", "#F0EAD8")

WIDTH = 440
DEPTH = 420
HEIGHT = 940


def build():
    parts = []
    # Rear axle wheels at z=0..220 (ry=90 centers Z at 0, so translate z=110)
    with s3d.facets(10):
        for side, wx in [("left", -200), ("right", 200)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"rear_wheel_{side}", 220, 40), *BLACK),
                x=wx,
                y=120,
                z=110,
                ry=90,
            )
            parts.append(wheel)

    # Upright steel box (z=110..880)
    body = s3d.at(
        s3d.material(s3d.box("charger_body", WIDTH, DEPTH, 770), *RED),
        x=0,
        y=0,
        z=110,
    )
    parts.append(body)

    # Angled dial panel on front face (y=-210)
    dial_panel = s3d.at(
        s3d.material(s3d.box("dial_panel", 320, 24, 220), *BLACK),
        x=0,
        y=-210,
        z=620,
    )
    parts.append(dial_panel)

    with s3d.facets(8):
        for idx, dx in enumerate([-80, 0, 80]):
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"meter_dial_{idx}", 56, 18), *DIAL),
                x=dx,
                y=-220,
                z=730,
                rx=90,
            )
            parts.append(dial)

    # Copper booster clamps on side bracket
    for side, cx in [("left", -235), ("right", 235)]:
        clamp = s3d.at(
            s3d.material(s3d.box(f"booster_clamp_{side}", 30, 60, 140), *COPPER),
            x=cx,
            y=-60,
            z=420,
        )
        parts.append(clamp)

    return s3d.assembly("shop_wheeled_battery_charger", *parts)
