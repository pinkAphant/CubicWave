"""Classic `chrome` (#c0c8d0) winged waiter corkscrew seated upright on its flared bell base with twin articulated lever arms."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("flared_bell_base", 74, 22, d2=44), *CHROME))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_column", 22, 124), *CHROME), z=22))
        parts.append(s3d.at(s3d.material(s3d.cone("top_cap", 34, 22, d2=14), *CHROME), z=146))
    # Twin articulated lever arms
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"lever_arm_{sx}", 10, 14, 56), *CHROME), x=sx * 24, z=96, ry=sx * 18))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spiral_worm", 10, 48), *STEEL), z=-4))
    return s3d.assembly("bar_corkscrew_winged", *parts)
