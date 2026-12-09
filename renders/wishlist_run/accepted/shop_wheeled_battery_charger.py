"""Heavy-duty wheeled battery starter-charger with copper booster clamps."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
COPPER = ("copper", "#B86E3C")
BLACK = ("plastic", "#22252A")
CHROME = ("chrome", "#D2D8DE")

WIDTH = 440
DEPTH = 420
HEIGHT = 940


def build():
    parts = []
    # Rear axle wheels at z=0 (d=140)
    with s3d.facets(10):
        for side, wx in [("left", -180), ("right", 180)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"rear_wheel_{side}", 140, 44), *BLACK),
                x=wx,
                y=150,
                z=70,
                rx=90,
            )
            parts.append(wheel)

    # Upright steel box (z=140..820)
    box = s3d.at(s3d.material(s3d.box("charger_box", WIDTH, DEPTH, 680), *RED), z=140)
    parts.append(box)

    # Angled dial panel on front (y=-210)
    dial_panel = s3d.at(
        s3d.material(s3d.box("dial_panel", 320, 24, 180), *BLACK),
        y=-210,
        z=580,
        rx=12,
    )
    parts.append(dial_panel)

    with s3d.facets(10):
        for idx, dx in enumerate([-80, 0, 80]):
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"meter_dial_{idx}", 56, 20), *CHROME),
                x=dx,
                y=-224,
                z=650,
                rx=90,
            )
            parts.append(dial)

    # Copper booster clamps on side (+X)
    with s3d.facets(10):
        for side, cy in [("pos", -80), ("neg", 40)]:
            clamp = s3d.at(
                s3d.material(s3d.cylinder(f"booster_clamp_{side}", 48, 110), *COPPER),
                x=220,
                y=cy,
                z=320,
            )
            parts.append(clamp)

    # Top handlebar (z=820..940)
    handle_l = s3d.at(s3d.material(s3d.box("handle_l", 24, 24, 120), *CHROME), x=-160, y=160, z=820)
    handle_r = s3d.at(s3d.material(s3d.box("handle_r", 24, 24, 120), *CHROME), x=160, y=160, z=820)
    handle_bar = s3d.at(s3d.material(s3d.box("handle_bar", 344, 24, 24), *CHROME), y=160, z=916)
    parts.extend([handle_l, handle_r, handle_bar])

    return s3d.assembly("shop_wheeled_battery_charger", *parts)
