"""2080x5340x2720 mm broadcast television news van with roof microwave mast, dish, and AC pod."""
import sand3d as s3d

VAN_BLUE = ("painted_metal", "#2E4C78")
ALU = ("aluminium", "#C8D0D6")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243444")
LIGHT = ("light", "#F2E8B2")
RED = ("light", "#C42A24")


def build():
    parts = []
    # Wheels (d=680, centers at z=340)
    with s3d.facets(14):
        for sx in (-1, 1):
            for wy in (-1580, 1520):
                tire = s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{wy}", 680, 240), *RUBBER), x=sx * 920, y=wy, z=340, ry=90)
                parts.append(tire)

    # Main van body (2080 x 5340 x 1880 at z=340..2220)
    body = s3d.at(s3d.material(s3d.box("van_body", 2080, 5340, 1880), *VAN_BLUE), z=340)
    body = s3d.chamfer(body, 48)
    parts.append(body)

    # Windshield, side windows, headlights, bumper
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1760, 36, 560), *GLASS), y=-2674, z=1320))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_win_{sx}", 36, 1120, 520), *GLASS), x=sx * 1044, y=-1420, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 220, 44, 160), *LIGHT), x=sx * 760, y=-2678, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box(f"taillight_{sx}", 160, 44, 320), *RED), x=sx * 960, y=2678, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 2040, 120, 220), *RUBBER), y=-2640, z=360))

    # Roof AC pod (z=2220..2460)
    parts.append(s3d.at(s3d.material(s3d.box("roof_ac_pod", 960, 1180, 240), *ALU), x=-320, y=680, z=2220))

    # Roof-mounted telescoping microwave mast + parabolic dish (reaches z=2720)
    parts.append(s3d.at(s3d.material(s3d.box("mast_base", 260, 260, 320), *ALU), x=480, y=1240, z=2220))
    parts.append(s3d.at(s3d.material(s3d.box("mast_mast", 96, 96, 480), *ALU), x=480, y=1240, z=2540))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("parabolic_dish", 460, 120), *ALU), x=480, y=1240, z=2490))

    return s3d.assembly("roadtrip_mobile_tv_news_van", *parts)
