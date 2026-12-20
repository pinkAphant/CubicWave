"""Stylized low-poly 1250x780x1780 mm hand-pushed yellow popcorn kettle cart at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B820")
STEEL = ("steel", "#C4CCD4")
DARK = ("painted_metal", "#22262C")
RED = ("painted_metal", "#D93829")
CREAM = ("painted_metal", "#F5EEDB")


def build():
    parts = []
    with s3d.facets(12):
        # Two large spoked wheels at z=0 (d=360)
        for side, wx in [("left", -485), ("right", 485)]:
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{side}", 360, 44), *DARK), x=wx - 22, z=180, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{side}", 110, 56), *YELLOW), x=wx - 28, z=180, ry=90)
            parts.extend([wheel, hub])

        # Axle bar + chassis frame
        axle = s3d.at(s3d.material(s3d.box("cart_axle_bar", 980, 48, 48), *DARK), z=156)
        chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 920, 620, 60), *YELLOW), z=220)
        parts.extend([axle, chassis])

        # Main cart body box + fold-out side tray
        body = s3d.at(s3d.material(s3d.box("cart_body_box", 860, 560, 480), *YELLOW), z=280)
        tray = s3d.at(s3d.material(s3d.box("fold_out_side_tray", 260, 480, 36), *CREAM), x=540, z=640)
        parts.extend([body, tray])

        # Suspended steel popping kettle on top
        kettle_stem = s3d.at(s3d.material(s3d.box("kettle_support_post", 64, 64, 220), *DARK), x=-180, z=760)
        kettle = s3d.at(s3d.material(s3d.sphere("popping_kettle", 340), *STEEL), x=-180, z=920)
        kettle_lid = s3d.at(s3d.material(s3d.cone("kettle_lid_cone", 240, 120, d2=40), *RED), x=-180, z=1220)
        parts.extend([kettle_stem, kettle, kettle_lid])

        # Striped canopy awning on 4 corner posts reaching z=1780
        for px in (-400, 400):
            for py in (-250, 250):
                post = s3d.at(s3d.material(s3d.box(f"canopy_post_{px}_{py}", 36, 36, 620), *DARK), x=px, y=py, z=760)
                parts.append(post)
        canopy = s3d.at(s3d.material(s3d.box("canopy_roof", 980, 720, 80), *RED), z=1380)
        canopy_top = s3d.at(s3d.material(s3d.box("canopy_crown", 920, 660, 320), *CREAM), z=1460)
        parts.extend([canopy, canopy_top])

        # Twin push handles extending to x=+625 (width 1250 mm)
        for side, hy in [("left", -220), ("right", 220)]:
            handle = s3d.at(s3d.material(s3d.box(f"push_handle_{side}", 220, 36, 36), *DARK), x=515, y=hy, z=720)
            parts.append(handle)

    return s3d.assembly("ev_popcorn_wagon_push_kettle_cart", *parts)
