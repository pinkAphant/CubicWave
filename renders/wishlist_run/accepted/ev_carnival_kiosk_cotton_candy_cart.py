"""Pastel pink wheeled carnival cotton-candy cart with spun-sugar bowl and dome."""
import sand3d as s3d

PINK = ("painted_metal", "#E878A8")
ALU = ("aluminium", "#C8D0D8")
GLASS = ("glass", "#B8D8E8")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D8DEE6")
WHITE = ("painted_metal", "#F4F2EC")

WIDTH = 1350
DEPTH = 820
HEIGHT = 1950


def build():
    parts = []
    # 4 rubber wheels at z=0..240 (rx=90 centers Z at 0, so z=120 centers wheel)
    with s3d.facets(8):
        for wx in (-520, 520):
            for wy in (-340, 340):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 240, 60), *RUBBER),
                    x=wx,
                    y=wy,
                    z=120,
                    rx=90,
                )
                parts.append(wheel)

    # Pastel pink cart body (z=220..920)
    cart_body = s3d.at(
        s3d.material(s3d.box("cotton_candy_cart_body", WIDTH, DEPTH, 700), *PINK),
        z=220,
    )
    parts.append(cart_body)

    # White counter apron band (z=820..920)
    counter_band = s3d.at(
        s3d.material(s3d.box("cart_counter_apron", WIDTH + 20, DEPTH + 20, 100), *WHITE),
        z=820,
    )
    parts.append(counter_band)

    # Aluminium spun-sugar bowl on left counter (z=920..1120)
    with s3d.facets(12):
        bowl = s3d.at(
            s3d.material(s3d.cone("spun_sugar_bowl", 280, 200, d2=360), *ALU),
            x=-420,
            y=0,
            z=920,
        )
        parts.append(bowl)

        # Clear glass sneeze dome over bowl (z=1120..1420)
        dome = s3d.at(
            s3d.material(s3d.cylinder("sneeze_glass_dome", 380, 300), *GLASS),
            x=-420,
            y=0,
            z=1120,
        )
        parts.append(dome)

    # Cone rack on right counter (z=920..1220)
    cone_rack = s3d.at(
        s3d.material(s3d.box("cotton_cone_rack", 220, 220, 300), *CHROME),
        x=420,
        y=0,
        z=920,
    )
    parts.append(cone_rack)

    # Twin chrome canopy posts (z=920..1720)
    with s3d.facets(8):
        for px in (-580, 580):
            post = s3d.at(
                s3d.material(s3d.cylinder(f"canopy_post_{px}", 44, 800), *CHROME),
                x=px,
                y=280,
                z=920,
            )
            parts.append(post)

    # Striped pink/white canopy roof (z=1720..1950)
    canopy = s3d.at(
        s3d.material(s3d.box("carnival_canopy_roof", WIDTH, DEPTH, 120), *PINK),
        z=1830,
    )
    canopy_trim = s3d.at(
        s3d.material(s3d.box("canopy_white_trim", WIDTH - 40, DEPTH - 40, 120), *WHITE),
        z=1710,
    )
    parts.extend([canopy, canopy_trim])

    return s3d.assembly("ev_carnival_kiosk_cotton_candy_cart", *parts)
