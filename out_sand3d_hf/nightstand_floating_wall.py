"""nightstand_floating_wall — 480x360x240 mm floating birch wall nightstand, 1 sliding drawer."""
import sand3d as s3d

BIRCH = ("birch", "#D5B586")


def _drawer():
    """Full box drawer 440 wide x 304 deep x 180 tall, chamfered finger-grip front."""
    front = s3d.material(s3d.chamfer(s3d.box("drawer_front", 440, 18, 180), 8), *BIRCH)
    front = s3d.at(front, y=-161, z=0)
    back = s3d.material(s3d.box("drawer_back", 404, 12, 156), *BIRCH)
    back = s3d.at(back, y=146, z=14)
    left = s3d.material(s3d.box("drawer_side_l", 18, 304, 156), *BIRCH)
    left = s3d.at(left, x=-202, y=-6, z=14)
    right = s3d.material(s3d.box("drawer_side_r", 18, 304, 156), *BIRCH)
    right = s3d.at(right, x=202, y=-6, z=14)
    bot = s3d.material(s3d.box("drawer_bottom", 386, 304, 14), *BIRCH)
    bot = s3d.at(bot, y=-6, z=0)
    return s3d.group("drawer_slide", front, back, left, right, bot)


def build():
    parts = []
    # birch box: back at +Y (wall), front open drawer cavity
    parts.append(s3d.material(
        s3d.at(s3d.box("bottom_wall", 480, 340, 20), y=-10, z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("top_wall", 480, 340, 30), y=-10, z=210), *BIRCH))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_{tag}", 20, 360, 182), x=sx * 230, z=24), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("back_wall", 440, 20, 220), y=170, z=10), *BIRCH))
    # drawer seated in cavity
    drawer = s3d.at(_drawer(), z=24)
    s3d.joint("drawer_slide", drawer, on=s3d.bbox(parts[2], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 230))
    parts.append(drawer)
    return s3d.assembly("nightstand_floating_wall", *parts)
