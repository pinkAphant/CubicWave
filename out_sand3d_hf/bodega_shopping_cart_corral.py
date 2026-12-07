"""Nested row of 4 interlocked supermarket shopping carts between yellow corral rails."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B422")
CHROME = ("chrome", "#CDD4DA")
RED_PLASTIC = ("plastic", "#D6342C")
RUBBER = ("rubber", "#1D1F22")

W, D, H = 660, 1780, 980


def build():
    parts = []
    # Twin bolted yellow bumper rails flanking carts (x=±308, y=0, length=1780) + floor tie-bars
    for side, rx in (("left", -308), ("right", 308)):
        for rz, name in ((180, "low"), (480, "mid")):
            rail = s3d.at(s3d.material(s3d.box(f"corral_rail_{side}_{name}", 44, 1780, 44), *YELLOW), x=rx, y=0, z=rz)
            parts.append(rail)
        for p_i, py in enumerate((-850, 0, 850)):
            post = s3d.at(s3d.material(s3d.box(f"corral_post_{side}_{p_i+1}", 44, 44, 620), *YELLOW), x=rx, y=py, z=0)
            parts.append(post)

    # Low floor guide strips connecting corral rails and running directly under cart wheel tracks
    for cy in (-850, 0, 850):
        tie = s3d.at(s3d.material(s3d.box(f"corral_floor_tie_{cy}", 616, 40, 16), *YELLOW), x=0, y=cy, z=4)
        parts.append(tie)
    for wx in (-200, 200):
        track = s3d.at(s3d.material(s3d.box(f"wheel_guide_track_{wx}", 36, 1780, 12), *YELLOW), x=wx, y=0, z=4)
        parts.append(track)

    # 4 nested chrome tapered cart baskets staggered by 240 mm along Y
    for c_i in range(4):
        cy = -360 + c_i * 240
        # Wheel base frame (z=80..120) + 4 rubber wheels (z=0..90)
        with s3d.facets(6):
            for w_i, (wx, wy) in enumerate(((-200, -280), (200, -280), (-200, 280), (200, 280))):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_{c_i+1}_wheel_{w_i+1}", 84, 24), *RUBBER),
                    x=wx - 12, y=cy + wy, z=42, ry=90,
                )
                parts.append(wheel)
        # Connective wheelbase frame touching wheel tracks (stepped per cart to avoid coplanar Z-fighting)
        fx_off = 200 - c_i * 6
        z_off = c_i * 5
        chassis_l = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_frame_l", 22, 600, 24), *CHROME), x=-fx_off, y=cy, z=84 + z_off)
        chassis_r = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_frame_r", 22, 600, 24), *CHROME), x=fx_off, y=cy, z=84 + z_off)
        chassis_x = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_frame_x", fx_off * 2 + 20, 40, 24), *CHROME), x=0, y=cy, z=84 + z_off)
        riser_l = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_riser_l", 24, 36, 460), *CHROME), x=-fx_off, y=cy + 260, z=108 + z_off)
        riser_r = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_riser_r", 24, 36, 460), *CHROME), x=fx_off, y=cy + 260, z=108 + z_off)
        parts.extend([chassis_l, chassis_r, chassis_x, riser_l, riser_r])

        # Tapered chrome basket (stepped width & height per cart so nested carts never share coplanar faces)
        bw = 420 - c_i * 12
        b_bot = s3d.at(s3d.rect(bw, 560), z=540 + z_off)
        b_top = s3d.at(s3d.rect(bw + 60, 640), z=880 - z_off)
        basket_raw = s3d.loft(f"cart_{c_i+1}_basket", b_bot, b_top)
        basket_raw = s3d.at(s3d.material(basket_raw, *CHROME), x=0, y=cy)
        basket_cav = s3d.at(s3d.box(f"cart_{c_i+1}_basket_cav", bw - 40, 520, 320), x=0, y=cy, z=570 + z_off)
        basket = s3d.cut(basket_raw, basket_cav)
        parts.append(basket)

        # Red plastic push handle at rear (+Y) rising to z=980
        handle_l = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_handle_l", 20, 20, 96), *CHROME), x=-206, y=cy + 310, z=860)
        handle_r = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_handle_r", 20, 20, 96), *CHROME), x=206, y=cy + 310, z=860)
        handle_bar = s3d.at(s3d.material(s3d.box(f"cart_{c_i+1}_push_handle", 440, 32, 32), *RED_PLASTIC), x=0, y=cy + 310, z=948)
        parts.extend([handle_l, handle_r, handle_bar])

    return s3d.assembly("bodega_shopping_cart_corral", *parts)
