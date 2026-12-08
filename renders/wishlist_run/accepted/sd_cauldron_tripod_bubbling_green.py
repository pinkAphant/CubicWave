"""Cast-iron bubbling witch cauldron on tripod stand with glowing green potion."""
import sand3d as s3d

STEEL = ("steel", "#25282C")
POT = ("painted_metal", "#1D2024")
BREW = ("light", "#4EFF58")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 28, 420), *STEEL),
                x=0,
                y=220,
                z=0,
                rx=-18,
                rz=i * 120,
            )
            parts.append(leg)

        # Hollowed potbellied cauldron bowl seated on tripod at z=320
        bowl_outer = s3d.at(s3d.material(s3d.sphere("cauldron_bowl", 420), *POT), z=320)
        bowl_cut = s3d.at(s3d.cylinder("cauldron_cavity", 320, 220), z=480)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)

        # Glowing green potion surface
        brew = s3d.at(s3d.material(s3d.cylinder("green_potion_surface", 310, 40), *BREW), z=470)
        parts.append(brew)

        # Side bail handles
        for i, sx in enumerate((-1, 1)):
            handle = s3d.at(
                s3d.material(s3d.torus(f"bail_handle_{i}", 120, 20), *STEEL),
                x=sx * 200,
                z=520,
                ry=90,
            )
            parts.append(handle)

        # 6 rising bubble spheres
        with s3d.facets(6):
            for i in range(6):
                bx = -90 + (i % 3) * 90
                by = -40 + (i // 3) * 80
                bz = 510 + (i % 2) * 40
                bub = s3d.at(s3d.material(s3d.sphere(f"potion_bubble_{i}", 36), *BREW), x=bx, y=by, z=bz)
                parts.append(bub)

    return s3d.assembly("sd_cauldron_tripod_bubbling_green", *parts)
