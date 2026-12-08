"""Wooden autumn hayride wagon with spoked wheels, slatted bed, and six hay bales."""
import sand3d as s3d

OAK = ("oak", "#6B472B")
STEEL = ("steel", "#2E333A")
PINE = ("pine", "#8F623C")
HAY = ("pine", "#D2AA52")

WHEEL_D = 620
WHEEL_W = 90
DECK_W = 1180
DECK_L = 1800
DECK_Z = 280
DECK_H = 80


def _spoked_wheel(name, x_pos, y_pos):
    with s3d.facets(12):
        rim = s3d.at(s3d.material(s3d.tube(f"{name}_rim", WHEEL_D, WHEEL_D - 70, WHEEL_W), *STEEL), x=x_pos - WHEEL_W // 2, y=y_pos, z=310, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 110, WHEEL_W + 20), *OAK), x=x_pos - WHEEL_W // 2 - 10, y=y_pos, z=310, ry=90)
    parts = [rim, hub]
    for i in range(6):
        spoke = s3d.at(s3d.material(s3d.box(f"{name}_spoke_{i}", 24, 24, 240), *OAK), x=x_pos, y=y_pos, z=310)
        parts.append(s3d.at(spoke, ry=i * 60))
    return s3d.group(name, *parts)


def build():
    parts = []
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-580, -620), (580, -620), (-580, 620), (580, 620))):
            parts.append(_spoked_wheel(f"wheel_{i}", wx, wy))

    # Axle bars connecting wheels to under-deck frame
    for i, ay in enumerate((-620, 620)):
        parts.append(s3d.at(s3d.material(s3d.box(f"axle_{i}", 1240, 60, 60), *STEEL), y=ay, z=280))

    # Slatted pine flatbed deck
    for i in range(6):
        plank = s3d.at(s3d.material(s3d.box(f"deck_plank_{i}", 180, DECK_L, 40), *PINE), x=-450 + i * 180, z=DECK_Z)
        parts.append(plank)
    for i, sx in enumerate((-560, 560)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{i}", 40, DECK_L, 60), *OAK), x=sx, z=DECK_Z + 40))

    # Front hitch tongue + drawbar
    parts.append(s3d.at(s3d.material(s3d.box("hitch_tongue", 80, 420, 60), *OAK), y=-1080, z=DECK_Z + 10))
    parts.append(s3d.at(s3d.material(s3d.box("drawbar_ring", 120, 120, 20), *STEEL), y=-1260, z=DECK_Z + 10))

    # Six stacked hay bales (3 wide x 2 high)
    for row in range(2):
        for col in range(3):
            bale = s3d.at(s3d.material(s3d.box(f"hay_bale_{row}_{col}", 340, 480, 380), *HAY), x=-360 + col * 360, y=200, z=DECK_Z + 40 + row * 380)
            parts.append(bale)

    return s3d.assembly("sd_hayride_wagon_timber_flatbed_bales", *parts)
