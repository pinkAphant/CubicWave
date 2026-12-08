"""Stainless street hotdog push-cart with dual steam-well lids, condiment rack, bicycle wheels, and striped umbrella."""
import sand3d as s3d

STEEL = ("steel", "#C8D0D8")
DARK = ("painted_metal", "#22262C")
RUBBER = ("rubber", "#1E2024")
UMBRELLYEL = ("fabric", "#E8B820")
UMBRELLYRED = ("fabric", "#D43838")
COND = ("plastic", "#E8E4D8")

WIDTH = 1650
DEPTH = 920
HEIGHT = 2250


def build():
    parts = []
    # 4 bicycle wheels at z=0 (d=280, rx=90 -> z=0..280)
    with s3d.facets(12):
        for wx in (-620, 620):
            for wy in (-380, 380):
                wh = s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 280, 48), *RUBBER), x=wx, y=wy, z=140, rx=90)
                parts.append(wh)

    # Lower chassis frame (z=220..280)
    chassis = s3d.at(s3d.material(s3d.box("chassis_frame", 1420, 720, 60), *DARK), z=220)
    parts.append(chassis)

    # Main stainless cart body (z=280..880)
    body = s3d.at(s3d.material(s3d.box("cart_body", 1420, 720, 600), *STEEL), z=280)
    parts.append(body)

    # Countertop (z=880..920)
    counter = s3d.at(s3d.material(s3d.box("countertop", 1480, 780, 40), *STEEL), z=880)
    parts.append(counter)

    # Dual steam-well lids (z=920..960)
    for lx in (-320, 0):
        lid = s3d.at(s3d.material(s3d.box(f"steam_lid_{lx}", 280, 420, 40), *STEEL), x=lx, y=-60, z=920)
        parts.append(lid)

    # Condiment rack on right (x=320..680, z=920..1120)
    rack = s3d.at(s3d.material(s3d.box("condiment_rack", 360, 320, 200), *COND), x=480, y=0, z=920)
    parts.append(rack)

    # Center pole (z=920..2050)
    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 48, 1130), *STEEL), x=0, y=0, z=920)
        parts.append(pole)

    # Striped umbrella canopy (z=2050..2250)
    with s3d.facets(8):
        umb1 = s3d.at(s3d.material(s3d.cone("umbrella_canopy_yel", 920, 200, d2=120), *UMBRELLYEL), x=0, y=0, z=2050)
        parts.append(umb1)
        for i in range(4):
            wedge = s3d.at(s3d.material(s3d.wedge(f"umbrella_wedge_{i}", 220, 220, 160), *UMBRELLYRED), x=0, y=0, z=2090, rz=i * 90)
            parts.append(wedge)

    return s3d.assembly("ev_concession_cart_hotdog_umbrella_cart", *parts)
