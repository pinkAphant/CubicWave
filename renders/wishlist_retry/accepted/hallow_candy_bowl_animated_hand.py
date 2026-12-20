"""Spiderweb candy bowl with a jointed skeletal hand reaching over the rim."""
import sand3d as s3d

METAL = ("painted_metal", "#1E2226")
ORANGE = ("plastic", "#F97316")
BONE = ("ceramic", "#E5E0D5")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("web_bowl_foot", 110, 18), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("web_bowl_body", 110, 105, d2=260), *METAL), z=18))
        parts.append(s3d.at(s3d.material(s3d.torus("web_bowl_rim", 252, 8), *METAL), z=123))
        parts.append(s3d.at(s3d.material(s3d.sphere("wrapped_chocolate_1", 48), *ORANGE), x=-48, y=-18, z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("wrapped_chocolate_2", 48), *ORANGE), x=42, y=-22, z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("wrapped_chocolate_3", 48), *ORANGE), x=0, y=42, z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("skeletal_palm", 62), *BONE), x=102, y=-42, z=112))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skeletal_wrist", 34, 58), *BONE), x=102, y=-42, z=72))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"skeletal_finger_{i}", 16, 72), *BONE), x=78 + i * 16, y=-72, z=122, rx=-35))
    return s3d.assembly("hallow_candy_bowl_animated_hand", *parts)
