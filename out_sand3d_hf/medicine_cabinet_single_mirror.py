"""Single-door white framed mirror medicine cabinet 480x150x680mm."""
import sand3d as s3d

W, D, H = 480, 680, 680
PAINTED = ("painted_metal", "#EFF1F2")
GLASS = ("glass", "#D6E4EC")
CHROME = ("chrome", "#CFD6DD")


def build():
    carcass = s3d.box("white_carcass", W, 125, H)
    cavity = s3d.at(s3d.box("cavity_tool", 440, 125, 640), y=-10, z=20)
    carcass = s3d.cut(carcass, cavity)
    s3d.material(carcass, *PAINTED)
    s3d.at(carcass, z=0)

    shelves = []
    for i, z in enumerate((220, 440)):
        shelves.append(s3d.at(s3d.material(s3d.box(f"glass_shelf_{i}", 440, 115, 6), *GLASS), z=z))

    trim = s3d.box("chrome_trim", W, 25, H)
    trim_cut = s3d.box("trim_tool", 456, 25, 656)
    trim = s3d.cut(trim, trim_cut)
    s3d.material(trim, *CHROME)
    s3d.at(trim, y=-125 / 2 - 12)
    glass = s3d.at(s3d.material(s3d.box("mirror_glass", 456, 6, 656), *GLASS), y=-125 / 2 - 24)

    door = s3d.group("mirror_door_leaf", trim, glass)
    s3d.joint("mirror_door", door, on=s3d.bbox(carcass, "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("medicine_cabinet_single_mirror", carcass, *shelves, door)
