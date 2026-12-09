"""Spring garden bistro table set with glass top, brunch plates, and tulip vase."""
import sand3d as s3d

METAL = ("painted_metal", "#F4F0EA")
GLASS = ("glass", "#DCEEF4")
PLATE = ("ceramic", "#F4B8CC")
VASE = ("ceramic", "#EAE4D8")
TULIP = ("leaf", "#E85A7A")

WIDTH = 780
DEPTH = 780
HEIGHT = 760


def build():
    parts = []
    with s3d.facets(10):
        # Pedestal base & column (z=0..690)
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 420, 40), *METAL), z=0)
        col = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 90, 650), *METAL), z=40)
        parts.extend([base, col])

        # Glass tabletop (z=690..710)
        top = s3d.at(s3d.material(s3d.cylinder("glass_tabletop", WIDTH, 20), *GLASS), z=690)
        parts.append(top)

        # Two brunch plates (z=710..724)
        with s3d.facets(8):
            for idx, px in enumerate((-220, 220)):
                plate = s3d.at(
                    s3d.material(s3d.cylinder(f"brunch_plate_{idx}", 220, 14), *PLATE),
                    x=px,
                    y=-120,
                    z=710,
                )
                parts.append(plate)

        # Ceramic tulip vase + tulip bloom (z=710..760)
        with s3d.facets(8):
            vase = s3d.at(
                s3d.material(s3d.cone("tulip_vase", 90, 36, d2=56), *VASE),
                x=0,
                y=120,
                z=710,
            )
            bloom = s3d.at(
                s3d.material(s3d.sphere("tulip_bloom", 44), *TULIP),
                x=0,
                y=120,
                z=716,
            )
            parts.extend([vase, bloom])

    return s3d.assembly("sd_spring_tea_cart_bistro_egg_brunch", *parts)
