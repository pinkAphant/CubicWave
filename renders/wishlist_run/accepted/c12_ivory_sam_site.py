"""Rust C12 ivory skin sam site seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
STEEL = ("steel", "#34383E")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_ring", 1200, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal", 420, 620), *WALNUT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turntable", 520, 120), *BRASS), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_hub", 340, 560), *IVORY), z=860))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tube_{i}", 180, 900), *IVORY), x=-220 + i * 145, z=1120, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("radar_mast", 80, 80, 520), *STEEL), x=380, z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("radar_dish", 420, 60), *BRASS), x=380, z=1380, ry=90))
    return s3d.assembly("c12_ivory_sam_site", *parts)
