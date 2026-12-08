"""Stylized low-poly carousel prancing steed on a brass spiral pole."""
import sand3d as s3d

CREAM = ("painted_metal", "#F0ECE2")
BRASS = ("brass", "#D8AE42")
RED = ("painted_metal", "#C82828")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Vertical brass pole seated at z=0
        pole_base = s3d.at(s3d.material(s3d.cylinder("pole_base", 180, 40), *BRASS), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("spiral_pole", 48, 2110), *BRASS), z=40)
        parts.extend([pole_base, pole])

        # Prancing horse body (z=820..1220)
        barrel = s3d.at(s3d.material(s3d.cylinder("horse_barrel", 320, 560), *CREAM), x=-280, z=1020, ry=90)
        chest = s3d.at(s3d.material(s3d.box("horse_chest", 260, 240, 320), *CREAM), x=220, z=920)
        neck = s3d.at(s3d.material(s3d.box("horse_neck", 180, 180, 360), *CREAM), x=320, z=1120, ry=24)
        head = s3d.at(s3d.material(s3d.box("horse_head", 260, 140, 160), *CREAM), x=460, z=1380)
        muzzle = s3d.at(s3d.material(s3d.box("horse_muzzle", 120, 110, 110), *CREAM), x=600, z=1360)
        parts.extend([barrel, chest, neck, head, muzzle])

        # Four prancing legs (front pair raised, rear pair extended back)
        for i, (lx, ly, lz, rx) in enumerate([
            (240, -85, 680, 32),
            (240, 85, 680, 32),
            (-220, -85, 520, -28),
            (-220, 85, 520, -28),
        ]):
            leg = s3d.at(s3d.material(s3d.box(f"horse_leg_{i}", 72, 72, 420), *CREAM), x=lx, y=ly, z=lz, ry=rx)
            parts.append(leg)

        # Brass saddle trim & red bridle
        saddle = s3d.at(s3d.material(s3d.box("saddle_trim", 260, 340, 48), *BRASS), x=-20, z=1180)
        bridle = s3d.at(s3d.material(s3d.box("bridle", 48, 156, 120), *RED), x=540, z=1370)
        mane = s3d.at(s3d.material(s3d.box("horse_mane", 140, 48, 280), *DARK), x=260, z=1180, ry=24)
        parts.extend([saddle, bridle, mane])

    return s3d.assembly("ev_carousel_ride_prancing_steed_pole", *parts)
