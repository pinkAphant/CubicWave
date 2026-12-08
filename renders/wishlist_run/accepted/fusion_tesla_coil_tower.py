"""High-voltage laboratory Tesla coil arc tower with toroid breakout terminal."""
import sand3d as s3d

WALNUT = ("walnut", "#6E462A")
COPPER = ("copper", "#C67B48")
ALUM = ("aluminium", "#CFD6DC")
STEEL = ("brushed_steel", "#7A828A")


def build():
    parts = []
    # Walnut transformer base box (680 x 680 x 340 at z=0)
    base_box = s3d.at(s3d.material(s3d.box("transformer_base_box", 680, 680, 340), *WALNUT), z=0)
    parts.append(base_box)

    with s3d.facets(12):
        # Tall copper secondary winding column (z=340..1420)
        for i in range(6):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"secondary_coil_{i}", 220, 160), *COPPER),
                    z=360 + i * 180,
                )
            )
        # Spun aluminium 580 mm top toroid breakout terminal (z=1420..1950)
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("toroid_stem", 120, 240), *STEEL),
                z=1420,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.torus("toroid_terminal", 440, 140), *ALUM),
                z=1660,
            )
        )

    return s3d.assembly("fusion_tesla_coil_tower", *parts)
