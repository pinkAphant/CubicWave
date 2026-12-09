"""36-bar wind-chime percussion tree on tripod stand."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
ALUM = ("aluminium", "#DCE2E8")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 22, 420), *STEEL), x=0, y=0, z=0, rz=i * 120, ry=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 28, 1080), *STEEL), x=0, y=0, z=70))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_bar", 24, 480), *WALNUT), x=-240, y=0, z=1126, ry=90))
        for i in range(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chime_{i}", 14, 260 + i * 18), *ALUM), x=-200 + i * 36, y=0, z=820 - i * 12))
    return s3d.assembly("hobby_chime_bar_percussion_stand", *parts)
