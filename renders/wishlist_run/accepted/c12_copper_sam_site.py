"""Rust C12 copper skin sam site seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("painted_metal", "#3a8e7e")
STEEL = ("steel", "#343a40")
GLASS = ("glass", "#9fd8cf")

BASE_W = 1200
BASE_D = 1200
BASE_H = 120


def build():
    parts = []
    # Octagonal base pad seated at z=0
    with s3d.facets(8):
        pad = s3d.at(s3d.material(s3d.cylinder("base_pad", BASE_W, BASE_H), *OXIDE), z=0)
        parts.append(pad)

    # Central rotating launcher pedestal
    with s3d.facets(8):
        pedestal = s3d.at(s3d.material(s3d.cylinder("launcher_pedestal", 420, 620), *STEEL), z=BASE_H)
        parts.append(pedestal)

    # Four launch tubes in a 2x2 cluster, tilted up 20 degrees
    with s3d.facets(8):
        for i, (tx, ty) in enumerate([(-170, -170), (170, -170), (-170, 170), (170, 170)]):
            tube = s3d.at(s3d.material(s3d.tube(f"launch_tube_{i}", 220, 160, 1150), *COPPER), x=tx, y=ty, z=BASE_H + 420, rx=-20)
            parts.append(tube)

    # Rear radar dish on mast
    mast = s3d.at(s3d.material(s3d.box("radar_mast", 120, 120, 900), *STEEL), x=0, y=420, z=BASE_H)
    parts.append(mast)
    with s3d.facets(8):
        dish = s3d.at(s3d.material(s3d.cylinder("radar_dish", 680, 120), *OXIDE), x=0, y=420, z=BASE_H + 900, rx=75)
        parts.append(dish)

    return s3d.assembly("c12_copper_sam_site", *parts)
