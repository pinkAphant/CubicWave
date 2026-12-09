"""Rust C12 industrial skin sam site seated at z=0: safety orange (#f06418) and dark slate (#2f353b) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

SLATE = ("painted_metal", "#2F353B")
ORANGE = ("painted_metal", "#F06418")
STEEL = ("steel", "#343A40")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_ring", 1200, 120), *SLATE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal", 420, 620), *ORANGE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turntable", 520, 120), *STEEL), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_hub", 300, 560), *ORANGE), z=860))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tube_{i}", 220, 760), *SLATE),
                                x=-380 if i % 2 == 0 else 380, y=-380 if i < 2 else 380, z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("radar_mast", 80, 520), *STEEL), x=420, y=420, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("radar_dish", 420, 60), *ORANGE), x=420, y=420, z=1590))
    return s3d.assembly("c12_ind_sam_site", *parts)
