"""Stylized low-poly 4-burner propane flat-top griddle street cart."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
CHROME = ("chrome", "#D0D6DC")
BRUSHED = ("brushed_steel", "#AEB6BE")
BLACK = ("painted_metal", "#1E2024")
PROPANE = ("painted_metal", "#C8CDD2")
RED = ("painted_metal", "#B82E26")


def build():
    parts = []
    # 4 heavy rubber wheels at z=0..220 (ry=90 centers Z at 0)
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-620, -320), (620, -320), (-620, 320), (620, 320))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{i}", 220, 64), *BLACK), x=wx, y=wy, z=110, ry=90))

    # Main cart chassis box (1240 x 640 x 680 at z=220..900)
    chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 1240, 640, 680), *STEEL), x=0, y=0, z=220)
    parts.append(chassis)

    # 4-burner flat-top griddle deck (1280 x 680 x 40 at z=900..940)
    griddle_deck = s3d.at(s3d.material(s3d.box("griddle_deck", 1280, 680, 40), *BRUSHED), x=0, y=0, z=900)
    parts.append(griddle_deck)

    # 4 burner rings on griddle deck (z=940..960)
    with s3d.facets(8):
        for i, bx in enumerate((-420, -140, 140, 420)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"burner_ring_{i}", 140, 20), *BLACK), x=bx, y=0, z=940))

    # Side prep trays on -X and +X ends (x=+-720, 160 x 560 x 60 at z=900..960)
    for side, sx in (("left", -720), ("right", 720)):
        parts.append(s3d.at(s3d.material(s3d.box(f"prep_tray_{side}", 160, 560, 60), *CHROME), x=sx, y=0, z=900))

    # Under-shelf propane cylinder on +Y side (y=320..440, z=220..620)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("propane_tank", 200, 400), *PROPANE), x=420, y=420, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("propane_valve", 48, 60), *RED), x=420, y=420, z=620))

    return s3d.assembly("ev_concession_cart_propane_flat_griddle", *parts)
