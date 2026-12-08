"""Three-way Y-shaped collapsible cat crinkle play tunnel with peek hole."""
import sand3d as s3d

BLUE = ("fabric", "#2A68C8")
ORANGE = ("fabric", "#FF924C")
CREAM = ("fabric", "#F4EAD8")
BALL = ("velvet", "#E84858")


def build():
    parts = []
    # Three-way Y-shaped collapsible crinkle tunnel arms (920 x 780 x 260 mm)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("arm_left", 260, 200, 460), *BLUE), x=-230, y=0, z=130, ry=90))
        parts.append(s3d.at(s3d.material(s3d.tube("arm_right", 260, 200, 460), *ORANGE), x=230, y=0, z=130, ry=-90))
        parts.append(s3d.at(s3d.material(s3d.tube("arm_back", 260, 200, 520), *BLUE), y=130, z=130, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("center_hub", 280), *CREAM), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("hanging_ball", 64), *BALL), y=-140, z=0))

    return s3d.assembly("pet_cat_tunnel_3way_crinkle", *parts)
