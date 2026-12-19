"""Foam-rose teddy bear in a clear acrylic gift box (210x210x320 mm)."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
VELVET = ("velvet", "#1e2226")
ROSE = ("velvet", "#dc2626")


def build():
    parts = []
    # Clear acrylic display cube (210x210x210) with open top
    cube = s3d.box("display_cube", 210, 210, 210)
    cube = s3d.at(cube, z=0)
    cavity = s3d.at(s3d.box("cube_cavity", 194, 194, 200), z=8)
    cube = s3d.cut(cube, cavity)
    parts.append(s3d.material(cube, *GLASS))

    # Satin ribbon band framing the cube
    ribbon = s3d.box("satin_ribbon", 214, 214, 26)
    ribbon = s3d.at(ribbon, z=92)
    parts.append(s3d.material(ribbon, *VELVET))

    # Seated teddy bear formed of dense mini rosebuds
    with s3d.facets(8):
        body = s3d.sphere("bear_body", 110)
        body = s3d.at(body, z=8)
        parts.append(s3d.material(body, *ROSE))
        head = s3d.sphere("bear_head", 78)
        head = s3d.at(head, z=100)
        parts.append(s3d.material(head, *ROSE))
        for sx in (-1, 1):
            ear = s3d.sphere(f"bear_ear_{sx}", 30)
            ear = s3d.at(ear, x=sx * 28, z=160)
            parts.append(s3d.material(ear, *ROSE))
            arm = s3d.sphere(f"bear_arm_{sx}", 40)
            arm = s3d.at(arm, x=sx * 52, z=40)
            parts.append(s3d.material(arm, *ROSE))
            foot = s3d.sphere(f"bear_foot_{sx}", 44)
            foot = s3d.at(foot, x=sx * 30, y=-30, z=8)
            parts.append(s3d.material(foot, *ROSE))

    return s3d.assembly("val_rose_bear_forever_box", *parts)
