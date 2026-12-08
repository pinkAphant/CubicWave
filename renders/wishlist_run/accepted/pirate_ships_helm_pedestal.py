"""Ship's Helm Wheel Pedestal 760x540x1280 mm seated at z=0: fluted walnut helm post mounting an eight-spoked oak ship's wheel with brass hub and handles."""
import sand3d as s3d

WALNUT = ("walnut", "#543420")
OAK = ("oak", "#7A5230")
BRASS = ("brass", "#D8A84E")

PIECE_META = {"colliderMode": "box"}


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pedestal_foot", 340, 60), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 260, 40), *BRASS), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_post", 140, 760), *WALNUT), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 220, 40), *BRASS), z=860))
        parts.append(s3d.at(s3d.material(s3d.torus("wheel_rim", 560, 44), *OAK), z=1000, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 140, 120), *BRASS), z=1000, rx=90))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"wheel_spoke_{i}", 24, 24, 260), *OAK), z=1000, ry=i * 45))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"wheel_handle_{i}", 36, 36, 120), *OAK), z=1160, ry=i * 45))
    return s3d.assembly("pirate_ships_helm_pedestal", *parts)
