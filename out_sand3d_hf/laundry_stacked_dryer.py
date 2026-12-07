"""Commercial twin-deck stacked coin-op laundromat tumble dryer."""
import sand3d as s3d

WHITE = ("painted_metal", "#EBEFE8")
STEEL = ("brushed_steel", "#C2C8CE")
LED = ("light", "#3EE876")
CHROME = ("chrome", "#D8E0E6")
GLASS = ("glass", "#DFF0F4")

WIDTH = 800
DEPTH = 960
HEIGHT = 1980


def build():
    parts = []
    # Tall cabinet (800 x 922 x 1980) with two deeply hollowed circular stainless tumble drums
    cab_outer = s3d.at(s3d.material(s3d.box("dryer_cabinet", WIDTH, DEPTH - 38, HEIGHT), *WHITE), y=25, z=0)
    with s3d.facets(16):
        cut_bot = s3d.at(s3d.cylinder("dryer_drum_cut_bot", 580, 500), y=-435, z=480, rx=-90)
        cut_top = s3d.at(s3d.cylinder("dryer_drum_cut_top", 580, 500), y=-435, z=1460, rx=-90)
    cab = s3d.cut(cab_outer, cut_bot, cut_top)
    parts.append(cab)

    # Center horizontal coin-box and glowing green timer display strip at z=940..1080
    coin_strip = s3d.at(s3d.material(s3d.box("dryer_coin_strip", WIDTH - 40, 24, 140), *STEEL), y=-438, z=940)
    timer_led = s3d.at(s3d.material(s3d.box("dryer_timer_led", 240, 14, 40), *LED), y=-452, z=990)
    # Lower lint-trap grille vent (protruding 4 mm forward from y=-436)
    lint_grille = s3d.at(s3d.material(s3d.box("dryer_lint_grille", 560, 16, 110), *STEEL), y=-438, z=40)
    parts.extend([coin_strip, timer_led, lint_grille])

    # Two hinged circular chrome-and-glass porthole doors via dryer_door_bot & dryer_door_top
    for dname, dz in [("dryer_door_bot", 480), ("dryer_door_top", 1460)]:
        with s3d.facets(16):
            bezel = s3d.at(s3d.material(s3d.tube(f"{dname}_bezel", 640, 490, 32), *CHROME), y=-432, z=dz, rx=90)
            glass = s3d.at(s3d.material(s3d.cylinder(f"{dname}_glass", 500, 16), *GLASS), y=-440, z=dz, rx=90)
        latch = s3d.at(s3d.material(s3d.box(f"{dname}_latch", 36, 24, 120), *CHROME), x=296, y=-462, z=dz - 60)
        grp = s3d.group(f"{dname}_grp", bezel, glass, latch)
        parts.append(s3d.joint(dname, grp, on=s3d.bbox(cab, "-X-Y"), kind="revolute", axis="-Z", range=(0, 125)))

    return s3d.assembly("laundry_stacked_dryer", *parts)
