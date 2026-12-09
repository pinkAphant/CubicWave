"""Foam-rose teddy bear in a clear acrylic gift box, 210x210x320 mm."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
VELVET = ("velvet", "#1e2226")
ROSE = ("velvet", "#dc2626")


def build():
    parts = []
    # Clear acrylic display cube: 210 x 210 x 210 at z=0
    cube = s3d.box("display_cube", 210, 210, 210)
    cube = s3d.shell(cube, 10, open="+Z")
    parts.append(s3d.material(s3d.at(cube, z=0), *GLASS))

    # Satin ribbon framing the cube: bottom band + top band
    parts.append(s3d.material(s3d.at(s3d.box("ribbon_bottom", 214, 214, 26), z=0), *VELVET))
    parts.append(s3d.material(s3d.at(s3d.box("ribbon_top", 214, 214, 26), z=184), *VELVET))

    # Seated teddy bear formed of dense velvet mini rosebuds
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_body", 110), z=26), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_head", 76), z=118), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_ear_l", 30), x=-26, z=176), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_ear_r", 30), x=26, z=176), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_arm_l", 40), x=-48, z=60), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_arm_r", 40), x=48, z=60), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_foot_l", 44), x=-30, y=-30, z=26), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_foot_r", 44), x=30, y=-30, z=26), *ROSE))
        parts.append(s3d.material(s3d.at(s3d.sphere("bear_muzzle", 30), y=-34, z=140), *ROSE))

    return s3d.assembly("val_rose_bear_forever_box", *parts)
