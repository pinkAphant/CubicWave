"""Traditional slatted oak screw wine press seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
STEEL = ("steel", "#383D42")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-280, -280), (280, -280), (-280, 280), (280, 280)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 64, 64, 760), *OAK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("base_frame", 640, 640, 56), *OAK), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("press_basket_outer", 560, 420), *OAK), z=796))
        parts.append(s3d.at(s3d.material(s3d.cylinder("press_platen", 520, 48), *OAK), z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("press_screw", 56, 200), *STEEL), z=1228))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ratchet_bar", 36, 780), *STEEL), x=-390, z=1340, ry=90))
    return s3d.assembly("wf_euro_wooden_wine_press", *parts)
