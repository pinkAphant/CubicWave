"""Stylized low-poly ring toss stall (duck pond trough) with canopy."""
import sand3d as s3d

METAL = ("painted_metal", "#3898C8")
WATER = ("water", "#4EA8D4")
DUCK = ("plastic", "#F2C828")
WOOD = ("oak", "#8C5A32")
CANOPY = ("fabric", "#E8443A")


def build():
    parts = []
    # Horseshoe water trough (2500 x 1400 x 620)
    trough_outer = s3d.at(
        s3d.material(s3d.box("trough_outer", 2500, 1400, 620), *METAL),
        z=0,
    )
    trough_cut = s3d.at(
        s3d.box("trough_cut", 2340, 1240, 560),
        z=80,
    )
    trough = s3d.cut(trough_outer, trough_cut)
    parts.append(trough)

    # Water plane inside trough
    water = s3d.at(
        s3d.material(s3d.box("pond_water", 2320, 1220, 420), *WATER),
        z=80,
    )
    parts.append(water)

    # 12 floating toy ducks (6 per side)
    with s3d.facets(6):
        for i in range(6):
            dx = -960 + i * 384
            duck_l = s3d.at(
                s3d.material(s3d.sphere(f"duck_l_{i}", 140), *DUCK),
                x=dx,
                y=-520,
                z=500,
            )
            duck_r = s3d.at(
                s3d.material(s3d.sphere(f"duck_r_{i}", 140), *DUCK),
                x=dx,
                y=520,
                z=500,
            )
            parts.extend([duck_l, duck_r])

        # Canopy frame posts + roof
        for px in (-1160, 1160):
            for py in (-600, 600):
                post = s3d.at(
                    s3d.material(s3d.box(f"canopy_post_{px}_{py}", 70, 70, 2350), *WOOD),
                    x=px,
                    y=py,
                    z=0,
                )
                parts.append(post)

        roof = s3d.at(
            s3d.material(s3d.box("canopy_roof", 2500, 1400, 60), *CANOPY),
            z=2290,
        )
        parts.append(roof)

    return s3d.assembly("ev_ring_toss_stall_duck_pond_trough", *parts)
