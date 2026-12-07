"""nightstand_2drawer_walnut — 560x450x620 mm mid-century walnut 2-drawer nightstand."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3B22")


def _drawer(name):
    """Full box drawer 508 wide x 378 deep x 180 tall with bevel finger pull."""
    front = s3d.material(s3d.box(f"{name}_front", 508, 18, 180), *WALNUT)
    front = s3d.at(front, y=-201, z=-4)
    back = s3d.material(s3d.box(f"{name}_back", 508, 12, 160), *WALNUT)
    back = s3d.at(back, y=189, z=10)
    left = s3d.material(s3d.box(f"{name}_side_l", 18, 390, 160), *WALNUT)
    left = s3d.at(left, x=-228, y=-6, z=10)
    right = s3d.material(s3d.box(f"{name}_side_r", 18, 390, 160), *WALNUT)
    right = s3d.at(right, x=228, y=-6, z=10)
    bot = s3d.material(s3d.box(f"{name}_bottom", 420, 390, 14), *WALNUT)
    bot = s3d.at(bot, y=-6, z=0)
    # carved bevel finger pull under the front top edge
    pull = s3d.material(s3d.chamfer(s3d.box(f"{name}_pull", 140, 20, 20), 8), *WALNUT)
    pull = s3d.at(pull, y=-212, z=150)
    return s3d.group(name, front, back, left, right, bot, pull)


def build():
    parts = []
    # four tapered walnut legs d=42 h=154 (tops tucked into the bottom panel)
    for sx, tx in ((-1, "l"), (1, "r")):
        for sy, ty in ((-1, "f"), (1, "b")):
            with s3d.facets(8):
                leg = s3d.material(s3d.cone(f"leg_{tx}{ty}", 42, 154, d2=30), *WALNUT)
            parts.append(s3d.at(leg, x=sx * 245, y=sy * 185, z=0))
    # chamfered carcass panels z=150..620
    for sx, tag in ((-1, "l"), (1, "r")):
        side = s3d.material(s3d.chamfer(s3d.box(f"side_{tag}", 25, 450, 470), 4), *WALNUT)
        parts.append(s3d.at(side, x=sx * 267, z=150))
    for z, h, tag in ((150, 20, "bottom"), (370, 20, "mid"), (590, 30, "top")):
        panel = s3d.material(s3d.chamfer(s3d.box(f"panel_{tag}", 508, 415, h), 4), *WALNUT)
        parts.append(s3d.at(panel, y=2, z=z))
    # back panel flush to the rear face
    parts.append(s3d.material(
        s3d.at(s3d.box("back_panel", 508, 12, 440), y=219, z=170), *WALNUT))
    # two stacked drawers (cavities z=170..370 and 390..590), fronts recessed
    db = s3d.at(_drawer("drawer_bottom"), z=180)
    dt = s3d.at(_drawer("drawer_top"), z=400)
    s3d.joint("drawer_bottom", db, on=s3d.bbox(parts[5], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 300))
    s3d.joint("drawer_top", dt, on=s3d.bbox(parts[5], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 300))
    parts += [db, dt]
    return s3d.assembly("nightstand_2drawer_walnut", *parts)
