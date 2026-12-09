"""Red blown-glass hummingbird nectar feeder on a mini shepherd stand."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
GLASS = ("glass", "#D42626")
BRASS = ("brass", "#D9AC3C")
FLOWER = ("plastic", "#FFD426")


def build():
    parts = []
    with s3d.facets(8):
        # Mini shepherd stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 110, 14), *STEEL), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("stand_pole", 16, 390), *STEEL), z=14)
        hook = s3d.at(s3d.material(s3d.box("stand_hook", 48, 12, 12), *STEEL), x=20, z=400)
        parts.extend([base, pole, hook])

        # Brass base cup
        cup = s3d.at(s3d.material(s3d.cylinder("feeder_brass_base", 110, 24), *BRASS), z=140)
        parts.append(cup)

        # Red blown-glass teardrop reservoir
        res = s3d.at(s3d.material(s3d.sphere("glass_reservoir", 150), *GLASS), z=164)
        parts.append(res)

        # 4 yellow flower ports around the reservoir
        for i, (fx, fy) in enumerate([(68, 0), (-68, 0), (0, 68), (0, -68)]):
            port = s3d.at(
                s3d.material(s3d.cylinder(f"flower_port_{i}", 26, 24), *FLOWER),
                x=fx, y=fy, z=210, ry=90 if fx > 0 else -90 if fx < 0 else 0,
                rx=90 if fy > 0 else -90 if fy < 0 else 0,
            )
            parts.append(port)

    return s3d.assembly("pet_hummingbird_feeder_glass", *parts)
