"""linen_tower_bathroom_tall — 420x360x1840 mm tall bathroom linen tower, front at -Y, floor z=0."""
import sand3d as s3d

BIRCH = ("birch", "#EFECE6")
CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []
    # 80 mm plinth
    parts.append(s3d.material(
        s3d.at(s3d.box("plinth", 420, 360, 80), z=0), *BIRCH))
    # carcass sides / back / top, cavity clear 376 wide
    sides = {}
    for sx, tag in ((-1, "l"), (1, "r")):
        sides[tag] = s3d.material(
            s3d.at(s3d.box(f"side_{tag}", 22, 360, 1700), x=sx * 199, z=80), *BIRCH)
        parts.append(sides[tag])
    back = s3d.material(
        s3d.at(s3d.box("back_panel", 376, 20, 1700), y=160, z=80), *BIRCH)
    parts.append(back)
    # chamfered crown
    parts.append(s3d.material(
        s3d.at(s3d.box("crown", 420, 360, 60), z=1780), *BIRCH))
    # fixed horizontal separators
    parts.append(s3d.material(
        s3d.at(s3d.box("shelf_upper", 370, 336, 20), z=1020), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("shelf_lower", 370, 336, 20), z=800), *BIRCH))
    # two shelves in upper bay (235 mm clear bays)
    for i, z in enumerate((1255, 1490)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"upper_bay_shelf_{i}", 370, 320, 18), z=z), *BIRCH))
    # one shelf in lower cabinet
    parts.append(s3d.material(
        s3d.at(s3d.box("lower_bay_shelf", 370, 320, 18), z=430), *BIRCH))

    def door(name, x, z0, h):
        panel = s3d.material(
            s3d.at(s3d.box(f"{name}_panel", 180, 20, h - 8), x=x, y=-166, z=z0 + 4), *BIRCH)
        knob = s3d.at(s3d.material(
            s3d.cylinder(f"{name}_knob", 22, 16), *CHROME), rx=90, x=x - 65, y=-164, z=z0 + h / 2)
        return s3d.group(f"{name}_leaf", panel, knob)

    # upper tall towel cabinet door (z=1020..1780)
    du = door("door_upper", -90, 1036, 740)
    s3d.joint("door_upper", du, on=s3d.bbox(sides["l"], "-Y-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    # lower hamper cabinet door (z=90..790)
    dl = door("door_lower", -90, 90, 700)
    s3d.joint("door_lower", dl, on=s3d.bbox(sides["l"], "-Y-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    # mid sliding drawer (z=820..1000)
    tray = s3d.material(
        s3d.at(s3d.box("drawer_tray", 372, 336, 120), y=0, z=830), *BIRCH)
    front = s3d.material(
        s3d.at(s3d.box("drawer_front", 380, 22, 150), y=-168, z=825), *BIRCH)
    knob = s3d.at(s3d.material(
        s3d.cylinder("drawer_knob", 22, 16), *CHROME), rx=90, y=-164, z=900)
    dm = s3d.group("drawer_mid_leaf", tray, front, knob)
    s3d.joint("drawer_mid", dm, on=s3d.bbox(sides["r"], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 260))
    return s3d.assembly("linen_tower_bathroom_tall", *parts, du, dm, dl)
