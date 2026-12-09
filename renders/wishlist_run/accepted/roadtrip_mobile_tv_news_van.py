"""Broadcast television news van with roof-mounted microwave mast and dish."""
import sand3d as s3d

VAN_PAINT = ("painted_metal", "#2E4C78")
ALUMINIUM = ("aluminium", "#C8D0D6")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243848")
LIGHT = ("light", "#F4E8B8")
RED = ("light", "#D6342C")

W, L, H = 2080, 5340, 2720


def build():
    parts = []
    # 4 rubber tires (280 dia x 220 wide) at z=0..280
    with s3d.facets(14):
        for sx in (-1, 1):
            for sy in (-1, 1):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", 560, 220), *RUBBER),
                    x=sx * 920,
                    y=sy * 1620,
                    z=280,
                    ry=90,
                )
                parts.append(tire)

    # Main van body (2080 x 5340 x 1820 at z=280..2100)
    body = s3d.at(s3d.material(s3d.box("van_body", 2080, 5340, 1820), *VAN_PAINT), z=280)
    parts.append(body)

    # Windshield & side windows
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1780, 40, 620), *GLASS), y=-2675, z=1220))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_win_{sx}", 40, 1420, 560), *GLASS), x=sx * 1045, y=-1420, z=1260))

    # Front bumper, grille, headlights, mirrors
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 2040, 140, 220), *RUBBER), y=-2640, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("front_grille", 960, 40, 320), *RUBBER), y=-2675, z=720))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 260, 40, 180), *LIGHT), x=sx * 740, y=-2675, z=760))
        parts.append(s3d.at(s3d.material(s3d.box(f"mirror_{sx}", 120, 80, 140), *RUBBER), x=sx * 1080, y=-2280, z=1280))
        parts.append(s3d.at(s3d.material(s3d.box(f"taillight_{sx}", 140, 40, 320), *RED), x=sx * 960, y=2675, z=920))

    # Roof AC pod (z=2100..2340)
    parts.append(s3d.at(s3d.material(s3d.box("roof_ac_pod", 760, 920, 240), *ALUMINIUM), x=-420, y=680, z=2100))

    # Telescoping aluminium mast (z=2100..2720) + parabolic dish
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 140, 480), *ALUMINIUM), x=480, y=820, z=2100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_tube", 76, 140), *ALUMINIUM), x=480, y=820, z=2580))
        parts.append(s3d.at(s3d.material(s3d.cone("parabolic_dish", 420, 160, d2=80), *ALUMINIUM), x=480, y=820, z=2560))

    return s3d.assembly("roadtrip_mobile_tv_news_van", *parts)
