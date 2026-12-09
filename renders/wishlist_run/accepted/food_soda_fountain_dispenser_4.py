"""Four-valve countertop soda fountain beverage dispenser."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
DARK = ("plastic", "#23262C")
CHROME = ("chrome", "#D8DEE6")
FLAVORS = [
    ("cherry", ("light", "#FF595E")),
    ("orange", ("light", "#FFCA3A")),
    ("blue", ("light", "#42B8FF")),
    ("lime", ("light", "#24A848")),
]


def build():
    parts = []
    # Slotted drip grate at z=0..24
    parts.append(s3d.at(s3d.material(s3d.box("drip_grate", 420, 220, 24), *CHROME), y=-160, z=0))
    # Main brushed_steel housing at z=24..660
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_housing", 420, 320, 636), *STEEL), y=110, z=24))
    # 4 illuminated flavor marquees + 4 push levers on front (-Y)
    for i, (fname, mat) in enumerate(FLAVORS):
        mx = -144 + i * 96
        parts.append(s3d.at(s3d.material(s3d.box(f"marquee_{fname}", 76, 20, 110), *mat), x=mx, y=-56, z=480))
        parts.append(s3d.at(s3d.material(s3d.box(f"lever_{fname}", 28, 44, 64), *DARK), x=mx, y=-62, z=320))
        parts.append(s3d.at(s3d.material(s3d.box(f"nozzle_{fname}", 24, 36, 48), *CHROME), x=mx, y=-62, z=220))

    return s3d.assembly("food_soda_fountain_dispenser_4", *parts)
