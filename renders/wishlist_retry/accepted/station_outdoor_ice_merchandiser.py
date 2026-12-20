"""station_outdoor_ice_merchandiser — 1480x880x1680 mm outdoor bagged-ice freezer chest."""
import sand3d as s3d

METAL = ("painted_metal", "#eae8e0")
BLUE = ("painted_metal", "#2e5896")
CHROME = ("chrome", "#cfd6dc")
DARK = ("painted_metal", "#23262b")

W, D, H = 1480, 880, 1680


def build():
    parts = []
    # insulated box with hollowed interior cavity
    box = s3d.box("freezer_box", W, D, H - 120)
    box = s3d.at(box, z=0)
    cavity = s3d.at(s3d.box("cavity_tool", W - 120, D - 120, H - 300), z=120)
    box = s3d.cut(box, cavity)
    parts.append(s3d.material(box, *METAL))

    # ICE header band across the front top
    band = s3d.at(s3d.box("ice_header_band", W - 40, 30, 200), y=-(D // 2 + 15), z=H - 320)
    parts.append(s3d.material(band, *BLUE))

    # slanted twin chrome doors on the front face
    for sx, tag in ((-1, "l"), (1, "r")):
        door = s3d.at(s3d.box(f"door_{tag}", W // 2 - 20, 40, H - 400),
                      x=sx * (W // 4 - 5), y=-(D // 2 + 20), z=60)
        door = s3d.material(door, *CHROME)
        s3d.joint(f"door_{tag}_hinge", door,
                  on=s3d.bbox(box, "-Y-Z" if sx < 0 else "+Y-Z"),
                  kind="revolute", axis="Z", range=(0, 100))
        parts.append(door)

    # compressor grille on the rear face
    grille = s3d.at(s3d.box("compressor_grille", 600, 24, 400), y=D // 2 + 12, z=200)
    parts.append(s3d.material(grille, *DARK))
    with s3d.facets(8):
        for i in range(4):
            slat = s3d.at(s3d.cylinder(f"grille_slat_{i}", 24, 560),
                          x=-280, y=D // 2 + 24, z=250 + i * 90, ry=90)
            parts.append(s3d.material(slat, *DARK))
    return s3d.assembly("station_outdoor_ice_merchandiser", *parts)
