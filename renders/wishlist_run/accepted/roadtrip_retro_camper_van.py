"""1970s two-tone pop-top camper van with front spare tire and hinged roof tent."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D86A28")
CREAM = ("painted_metal", "#EFE8D8")
TIRE = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#9ED0EC")
FABRIC = ("fabric", "#C8B896")

WHEEL_D = 660
WHEEL_W = 220


def _wheel(name, x, y):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *TIRE),
                      x=x - WHEEL_W // 2, y=y, z=WHEEL_D // 2, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hubcap", 380, 24), *CHROME),
                      x=x + (WHEEL_W // 2 - 4 if x > 0 else -WHEEL_W // 2 - 20),
                      y=y, z=WHEEL_D // 2, ry=90)
    return [tire, hub]


def build():
    parts = []
    # Lower orange body (z=220..1080) and upper cream body (z=1080..1720)
    lower = s3d.at(s3d.material(s3d.box("van_lower_body", 1820, 4560, 860), *ORANGE), z=220)
    upper = s3d.at(s3d.material(s3d.box("van_upper_body", 1820, 4560, 640), *CREAM), z=1080)
    parts.extend([lower, upper])

    # Side windows, windshield, and rear door
    for side, sx in [("left", -916), ("right", 916)]:
        for idx, wy in enumerate([-1200, 0, 1200]):
            win = s3d.at(s3d.material(s3d.box(f"side_window_{side}_{idx}", 16, 960, 420), *GLASS),
                         x=sx, y=wy, z=1220)
            parts.append(win)
    windshield = s3d.at(s3d.material(s3d.box("front_windshield", 1560, 16, 460), *GLASS),
                        y=-2286, z=1200)
    parts.append(windshield)

    # Raised fabric pop-top roof tent on revolute hinge
    tent_base = s3d.at(s3d.material(s3d.box("pop_top_fabric", 1720, 4200, 320), *FABRIC), z=1720)
    tent_top = s3d.at(s3d.material(s3d.box("pop_top_roof", 1780, 4300, 200), *CREAM), z=2040)
    tent_group = s3d.group("pop_top_group", tent_base, tent_top)
    s3d.joint("pop_top_hinge", tent_group, on=s3d.bbox(upper, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 55))
    parts.append(tent_group)

    # Front spare tire mounted on nose
    with s3d.facets(14):
        spare = s3d.at(s3d.material(s3d.cylinder("front_spare_tire", 620, 200), *TIRE),
                       x=-100, y=-2280, z=620, rx=90)
        spare_hub = s3d.at(s3d.material(s3d.cylinder("front_spare_hubcap", 340, 24), *CHROME),
                           x=-100, y=-2468, z=620, rx=90)
        parts.extend([spare, spare_hub])

    # Four road wheels
    for wx in (-910, 910):
        for wy in (-1420, 1420):
            parts.extend(_wheel(f"wheel_{'l' if wx < 0 else 'r'}_{'f' if wy < 0 else 'r'}", wx, wy))

    return s3d.assembly("roadtrip_retro_camper_van", *parts)
