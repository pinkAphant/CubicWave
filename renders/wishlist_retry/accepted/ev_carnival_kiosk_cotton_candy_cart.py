"""Pastel pink wheeled carnival cotton-candy cart with spun-sugar bowl and dome."""
import sand3d as s3d

PINK = ("painted_metal", "#E878A8")
ALU = ("aluminium", "#C8D0D8")
GLASS = ("glass", "#B8D8E8")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D8DEE6")

WIDTH = 1350
DEPTH = 820
HEIGHT = 1950


def build():
    parts = []
    # 4 rubber wheels at z=0..260 (ry=90 centers Z at z=130)
    with s3d.facets(8):
        for wx in (-520, 520):
            for wy in (-310, 310):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 260, 60), *RUBBER),
                    x=wx - 30,
                    y=wy,
                    z=130,
                    ry=90,
                )
                parts.append(wheel)

    # Pastel pink cart body (z=200..960)
    body = s3d.at(s3d.material(s3d.box("cart_body", WIDTH, DEPTH, 760), *PINK), z=200)
    parts.append(body)

    # Chrome counter lip (z=960..980)
    counter = s3d.at(s3d.material(s3d.box("counter_lip", WIDTH + 40, DEPTH + 40, 20), *CHROME), z=960)
    parts.append(counter)

    # Aluminium spun-sugar bowl (z=980..1120)
    with s3d.facets(12):
        bowl = s3d.at(
            s3d.material(s3d.cylinder("spun_sugar_bowl", 420, 140), *ALU),
            x=-320,
            y=0,
            z=980,
        )
        parts.append(bowl)

    # Clear glass sneeze dome over bowl (z=1120..1420)
    with s3d.facets(8):
        dome = s3d.at(
            s3d.material(s3d.cylinder("sneeze_dome", 440, 300), *GLASS),
            x=-320,
            y=0,
            z=1120,
        )
        parts.append(dome)

    # Cone rack on right (z=980..1320)
    rack = s3d.at(s3d.material(s3d.box("cone_rack", 280, 240, 340), *ALU), x=420, y=0, z=980)
    parts.append(rack)

    # Twin canopy posts (z=980..1820)
    for px in (-600, 600):
        post = s3d.at(s3d.material(s3d.box(f"canopy_post_{px}", 44, 44, 840), *CHROME), x=px, y=0, z=980)
        parts.append(post)

    # Striped canopy roof (z=1820..1950)
    canopy = s3d.at(s3d.material(s3d.box("canopy_roof", WIDTH, DEPTH + 80, 130), *PINK), z=1820)
    parts.append(canopy)

    return s3d.assembly("ev_carnival_kiosk_cotton_candy_cart", *parts)
