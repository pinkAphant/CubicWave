"""Stylized low-poly yellow carnival corn-dog fryer trailer with dipping wells and roof sign."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B820")
RED = ("painted_metal", "#C9342C")
STEEL = ("brushed_steel", "#B8C2CC")
DARK = ("painted_metal", "#22262C")
WHITE = ("painted_metal", "#F4F2EC")

W, D, H = 2000, 1300, 2400


def build():
    parts = []
    # Four trailer wheels at z=0
    with s3d.facets(8):
        for wx in (-720, 720):
            for wy in (-480, 480):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"trailer_wheel_{wx}_{wy}", 240, 90), *DARK), x=wx, y=wy, z=120, rx=90))

    # Yellow trailer body (z=220..1080)
    body = s3d.at(s3d.material(s3d.box("trailer_body", W, D, 860), *YELLOW), z=220)
    parts.append(body)

    # Red counter apron band (z=820..960)
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", W + 20, D + 20, 140), *RED), z=820))

    # Brushed steel counter top (z=1080..1120)
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", W + 40, D + 40, 40), *STEEL), z=1080))

    # Twin dipping-batter wells & fryer basket rack on counter
    with s3d.facets(8):
        for bx in (-560, -320):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"batter_well_{bx}", 180, 120), *STEEL), x=bx, y=-200, z=1120))
        parts.append(s3d.at(s3d.material(s3d.box("fryer_rack", 480, 360, 160), *DARK), x=420, y=-100, z=1120))

    # Striped red-and-white awning canopy (z=1960..2080)
    parts.append(s3d.at(s3d.material(s3d.box("awning_canopy", W + 120, D + 160, 120), *RED), z=1960))
    for sx in (-600, 0, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_stripe_{sx}", 240, D + 170, 124), *WHITE), x=sx, z=1958))

    # Four corner canopy posts
    for px in (-920, 920):
        for py in (-580, 580):
            parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{px}_{py}", 60, 60, 840), *STEEL), x=px, y=py, z=1120))

    # Oversized corn-dog roof sign (z=2080..2400)
    parts.append(s3d.at(s3d.material(s3d.box("roof_sign_box", 1100, 240, 320), *RED), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("roof_sign_face", 980, 260, 200), *WHITE), z=2140))

    return s3d.assembly("ev_carnival_kiosk_corn_dog_fryer_stand", *parts)
